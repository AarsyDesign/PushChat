import base64
import hashlib
import hmac
import json
import os
import pathlib
import secrets
import time
import urllib.parse
import urllib.request
from fastapi import FastAPI, Request, Query, Response, HTTPException
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional, List
from database import (
    init_pushdm_db,
    upsert_google_user,
    get_user_by_id,
    authenticate_password_user, 
    get_tenant_balance, 
    deduct_credit_for_dm,
    list_rules,
    create_rule,
    toggle_rule,
    delete_rule
)

app = FastAPI(title="PushDM Engine", version="1.0.0")

# Mount static files folder
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

def _load_meta_verify_token():
    import os as _os
    v = _os.getenv("PUSHDM_META_VERIFY_TOKEN", "").strip()
    if v:
        return v
    try:
        return pathlib.Path("/opt/data/work/pushchat-staging/meta_verify_token.txt").read_text().strip()
    except Exception:
        return ""
VERIFY_TOKEN = _load_meta_verify_token()

@app.on_event("startup")
def on_startup():
    init_pushdm_db()

# Serve static landing page on root /
@app.get("/")
def serve_landing():
    landing_path = os.path.join(os.path.dirname(__file__), "landing.html")
    if os.path.exists(landing_path):
        return FileResponse(landing_path)
    return {"status": "ONLINE", "message": "Landing page not found"}

# Serve static dashboard on /app
@app.get("/app")
def serve_dashboard():
    dashboard_path = os.path.join(os.path.dirname(__file__), "index.html")
    if os.path.exists(dashboard_path):
        return FileResponse(dashboard_path)
    return {"status": "ONLINE", "message": "Dashboard not found"}

@app.get("/login")
def serve_login():
    login_path = os.path.join(os.path.dirname(__file__), "login.html")
    if os.path.exists(login_path):
        return FileResponse(login_path)
    return {"status": "ONLINE", "message": "Login page not found"}


# ---------------------------------------------------------------------------
# Login Google (OAuth 2.0) — menggantikan tombol "Meta Business Login" lama.
# Kredensial klien Google dibaca dari env PUSHDM_GOOGLE_CLIENT_ID /
# PUSHDM_GOOGLE_CLIENT_SECRET (dibuat pemilik di Google Cloud Console).
# Koneksi layanan lain (Instagram/Threads/dll.) dilakukan dari dalam
# dashboard setelah masuk, bukan lewat tombol login.
# ---------------------------------------------------------------------------
GOOGLE_CLIENT_ID = os.getenv("PUSHDM_GOOGLE_CLIENT_ID", "").strip()
GOOGLE_CLIENT_SECRET = os.getenv("PUSHDM_GOOGLE_CLIENT_SECRET", "").strip()
GOOGLE_REDIRECT_URI = os.getenv(
    "PUSHDM_GOOGLE_REDIRECT_URI", "https://pushdm.biz.id/auth/google/callback"
).strip()
SESSION_COOKIE = "pushdm_session"
OAUTH_STATE_COOKIE = "pushdm_oauth_state"
SESSION_TTL_SECONDS = 7 * 24 * 3600


def _session_secret() -> bytes:
    env_secret = os.getenv("PUSHDM_SESSION_SECRET", "").strip()
    if env_secret:
        return env_secret.encode("utf-8")
    secret_path = os.path.join(os.path.dirname(__file__), ".session_secret")
    try:
        if os.path.exists(secret_path):
            with open(secret_path, "r", encoding="utf-8") as fh:
                val = fh.read().strip()
            if val:
                return val.encode("utf-8")
        val = secrets.token_urlsafe(48)
        with open(secret_path, "w", encoding="utf-8") as fh:
            fh.write(val)
        try:
            os.chmod(secret_path, 0o600)
        except Exception:
            pass
        return val.encode("utf-8")
    except Exception:
        return b"pushdm-fallback-secret-change-me"


def _make_session_value(user: dict) -> str:
    payload = {
        "uid": user["id"],
        "email": user["email"],
        "name": user.get("name") or "",
        "exp": int(time.time()) + SESSION_TTL_SECONDS,
    }
    raw = base64.urlsafe_b64encode(json.dumps(payload).encode("utf-8")).decode("ascii")
    sig = hmac.new(_session_secret(), raw.encode("ascii"), hashlib.sha256).hexdigest()
    return raw + "." + sig


def _read_session(request: Request):
    raw_cookie = request.cookies.get(SESSION_COOKIE) or ""
    if "." not in raw_cookie:
        return None
    raw, sig = raw_cookie.rsplit(".", 1)
    expect = hmac.new(_session_secret(), raw.encode("ascii"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expect):
        return None
    try:
        payload = json.loads(base64.urlsafe_b64decode(raw.encode("ascii")).decode("utf-8"))
    except Exception:
        return None
    if int(payload.get("exp") or 0) < int(time.time()):
        return None
    return payload


def _http_post_form(url: str, data: dict) -> dict:
    body = urllib.parse.urlencode(data).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _http_get_json(url: str, bearer: str) -> dict:
    req = urllib.request.Request(url, method="GET")
    req.add_header("Authorization", "Bearer " + bearer)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


@app.get("/auth/google")
def google_login_start():
    if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET:
        return RedirectResponse(url="/login?google=unconfigured", status_code=302)
    state = secrets.token_urlsafe(24)
    params = {
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri": GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "access_type": "online",
        "prompt": "select_account",
    }
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(params)
    resp = RedirectResponse(url=url, status_code=302)
    resp.set_cookie(OAUTH_STATE_COOKIE, state, max_age=600, httponly=True, samesite="lax", secure=True)
    return resp


@app.get("/auth/google/callback")
def google_login_callback(
    request: Request,
    code: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    error: Optional[str] = Query(None),
):
    if error or not code:
        return RedirectResponse(url="/login?google=error", status_code=302)
    expected_state = request.cookies.get(OAUTH_STATE_COOKIE) or ""
    if not expected_state or not state or not hmac.compare_digest(state, expected_state):
        return RedirectResponse(url="/login?google=error", status_code=302)
    if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET:
        return RedirectResponse(url="/login?google=unconfigured", status_code=302)
    try:
        token = _http_post_form(
            "https://oauth2.googleapis.com/token",
            {
                "code": code,
                "client_id": GOOGLE_CLIENT_ID,
                "client_secret": GOOGLE_CLIENT_SECRET,
                "redirect_uri": GOOGLE_REDIRECT_URI,
                "grant_type": "authorization_code",
            },
        )
        access_token = token.get("access_token") or ""
        if not access_token:
            return RedirectResponse(url="/login?google=error", status_code=302)
        info = _http_get_json("https://openidconnect.googleapis.com/v1/userinfo", access_token)
    except Exception:
        return RedirectResponse(url="/login?google=error", status_code=302)
    email = (info.get("email") or "").strip().lower()
    if not email or info.get("email_verified") is False:
        return RedirectResponse(url="/login?google=error", status_code=302)
    user = upsert_google_user(email=email, name=info.get("name") or "", google_sub=info.get("sub") or "")
    resp = RedirectResponse(url="/app", status_code=302)
    resp.set_cookie(
        SESSION_COOKIE, _make_session_value(user),
        max_age=SESSION_TTL_SECONDS, httponly=True, samesite="lax", secure=True,
    )
    resp.delete_cookie(OAUTH_STATE_COOKIE)
    return resp


class PasswordLoginRequest(BaseModel):
    email: str
    password: str


@app.post("/api/v1/auth/login")
def password_login(req: PasswordLoginRequest):
    """Login email + kata sandi (sementara, sampai login Google aktif).
    Berhasil -> cookie sesi yang sama seperti login Google."""
    email = (req.email or "").strip().lower()
    user = authenticate_password_user(email, req.password or "")
    if not user:
        raise HTTPException(status_code=401, detail="Email atau kata sandi salah.")
    resp = JSONResponse(content={"status": "ok", "user": {"id": user["id"], "email": user["email"], "name": user.get("name") or ""}})
    resp.set_cookie(
        SESSION_COOKIE, _make_session_value(user),
        max_age=SESSION_TTL_SECONDS, httponly=True, samesite="lax", secure=True,
    )
    return resp


@app.get("/api/v1/auth/me")
def auth_me(request: Request):
    payload = _read_session(request)
    if not payload:
        raise HTTPException(status_code=401, detail="Belum masuk.")
    user = get_user_by_id(payload.get("uid") or "")
    if not user:
        raise HTTPException(status_code=401, detail="Sesi tidak berlaku lagi.")
    return {
        "authenticated": True,
        "user": {"id": user["id"], "email": user["email"], "name": user.get("name") or ""},
    }


@app.post("/api/v1/auth/logout")
def auth_logout():
    resp = JSONResponse(content={"status": "ok"})
    resp.delete_cookie(SESSION_COOKIE)
    return resp

# Halaman legal (syarat Pengaturan Dasar aplikasi Meta: URL privasi,
# ketentuan layanan, dan petunjuk penghapusan data pengguna)
@app.get("/privacy")
def serve_privacy():
    p = os.path.join(os.path.dirname(__file__), "privacy.html")
    if os.path.exists(p):
        return FileResponse(p)
    return {"status": "NOT_FOUND", "message": "Privacy page not found"}

@app.get("/terms")
def serve_terms():
    p = os.path.join(os.path.dirname(__file__), "terms.html")
    if os.path.exists(p):
        return FileResponse(p)
    return {"status": "NOT_FOUND", "message": "Terms page not found"}

@app.get("/data-deletion")
def serve_data_deletion():
    p = os.path.join(os.path.dirname(__file__), "data-deletion.html")
    if os.path.exists(p):
        return FileResponse(p)
    return {"status": "NOT_FOUND", "message": "Data deletion page not found"}

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "pushdm"}

# API Rules Management
class RuleCreatePayload(BaseModel):
    rule_name: str
    trigger_keywords: str
    reply_public_comment: Optional[str] = ""
    reply_dm_text: str
    button_label: Optional[str] = ""
    button_url: Optional[str] = ""
    require_follow: Optional[bool] = False

@app.get("/api/v1/rules")
def get_rules(tenant_id: str = Query("tenant_default")):
    rules = list_rules(tenant_id)
    return {"status": "success", "rules": rules}

@app.post("/api/v1/rules")
def add_rule(payload: RuleCreatePayload, tenant_id: str = Query("tenant_default")):
    rule_id = create_rule(tenant_id, payload.dict())
    # Cerminkan ke Tebar (best-effort; tidak menggagalkan pembuatan rule lokal)
    try:
        tebar_sync.sync_rule_created(rule_id, tenant_id)
    except Exception as e:
        print(f"Tebar sync (create) gagal untuk rule {rule_id}: {e}")
    return {"status": "success", "rule_id": rule_id}

@app.post("/api/v1/rules/{rule_id}/toggle")
def switch_rule(rule_id: str, tenant_id: str = Query("tenant_default")):
    new_state = toggle_rule(rule_id, tenant_id)
    if new_state is None:
        raise HTTPException(status_code=404, detail="Rule not found")
    try:
        tebar_sync.sync_rule_toggled(rule_id, tenant_id, new_state)
    except Exception as e:
        print(f"Tebar sync (toggle) gagal untuk rule {rule_id}: {e}")
    return {"status": "success", "is_active": new_state}

@app.delete("/api/v1/rules/{rule_id}")
def remove_rule(rule_id: str, tenant_id: str = Query("tenant_default")):
    # Hapus automation Tebar dulu selagi pemetaannya masih ada
    try:
        tebar_sync.sync_rule_deleted(rule_id, tenant_id)
    except Exception as e:
        print(f"Tebar sync (delete) gagal untuk rule {rule_id}: {e}")
    delete_rule(rule_id, tenant_id)
    return {"status": "success", "message": "Rule deleted"}

from automation_engine import process_comment_event
from incoming_dm_engine import process_incoming_dm_message
import asyncio

import tebar_client
import tebar_sync

# Webhook Tebar: menerima event automation.run / message.received dari Tebar.
# Verifikasi tanda tangan HMAC sesuai docs.tebar.app (header Tebar-Signature).
@app.post("/api/v1/tebar/webhook")
async def receive_tebar_webhook(request: Request):
    secret = tebar_client.get_webhook_secret()
    if not secret:
        raise HTTPException(status_code=503, detail="Tebar webhook is not configured")
    raw_body = await request.body()
    signature = request.headers.get("Tebar-Signature", "")
    if not tebar_client.verify_webhook_signature(raw_body, signature, secret):
        raise HTTPException(status_code=401, detail="Invalid Tebar signature")
    try:
        event = json.loads(raw_body.decode("utf-8"))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON body")
    result = tebar_sync.handle_webhook_event(event)
    return {"status": "ok", **result}

import doit_client
import doit_sync

# Webhook Doit.id (gateway pembayaran): menerima event payment.paid,
# payment.expired, invoice.created, dll. MODE LOG-ONLY: event hanya dicatat
# ke doit_webhook_events; belum ada aktivasi langganan dari sini.
# Verifikasi signature PayBridge-Signature (HMAC-SHA256) sesuai
# https://doit.id/docs/ — ditegakkan bila DOIT_WEBHOOK_SECRET terisi;
# bila kosong, event tetap diterima & dicatat tanpa verifikasi.
@app.post("/api/v1/doit/webhook")
async def receive_doit_webhook(request: Request):
    raw_body = await request.body()
    secret = doit_client.get_webhook_secret()
    signature_valid = None
    if secret:
        signature = request.headers.get("PayBridge-Signature", "")
        if not doit_client.verify_webhook_signature(raw_body, signature, secret):
            raise HTTPException(status_code=401, detail="Invalid Doit signature")
        signature_valid = True
    try:
        event = json.loads(raw_body.decode("utf-8"))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON body")
    result = doit_sync.handle_webhook_event(
        event,
        raw_payload=raw_body.decode("utf-8", "replace"),
        signature_valid=signature_valid,
    )
    return {"status": "ok", **result}

# Webhook Verification Meta
@app.get("/api/v1/meta/webhook")
def verify_meta_webhook(
    hub_mode: Optional[str] = Query(None, alias="hub.mode"),
    hub_verify_token: Optional[str] = Query(None, alias="hub.verify_token"),
    hub_challenge: Optional[str] = Query(None, alias="hub.challenge"),
):
    if hub_mode == "subscribe" and hub_verify_token == VERIFY_TOKEN:
        return Response(content=hub_challenge, media_type="text/plain")
    raise HTTPException(status_code=403, detail="Verification token mismatch")

@app.post("/api/v1/meta/webhook")
async def receive_meta_webhook(request: Request):
    payload = await request.json()
    
    # Proses webhook events asynchronously agar Meta langsung menerima response 200 OK (< 2 detik)
    try:
        # GERBANG STAGING (infra sendiri): event hanya DICATAT, tidak
        # diproses/dieksekusi, sampai PUSHDM_META_PROCESSING=1 ditetapkan
        # secara eksplisit. Menjaga persiapan tetap nonaktif.
        if os.getenv("PUSHDM_META_PROCESSING", "0") != "1":
            try:
                rec = {"received_at": __import__(chr(100)+chr(97)+chr(116)+chr(101)+chr(116)+chr(105)+chr(109)+chr(101)).datetime.utcnow().isoformat() + "Z", "payload": payload}
                with open("/opt/data/work/pushchat-staging/meta_webhook_events.jsonl", "a") as fh:
                    fh.write(json.dumps(rec) + "\n")
            except Exception as e:
                print(f"Meta webhook record error: {e}")
            return JSONResponse(status_code=200, content={"status": "EVENT_RECEIVED"})
        entries = payload.get("entry", [])
        for entry in entries:
            changes = entry.get("changes", [])
            for change in changes:
                field = change.get("field")
                value = change.get("value", {})
                
                # Event komentar Instagram
                if field == "comments":
                    asyncio.create_task(asyncio.to_thread(process_comment_event, value))
        
        # Event Pesan Masuk Instagram (Incoming DM & Story Replies)
        for entry in entries:
            messagings = entry.get("messaging", [])
            for msg_ev in messagings:
                asyncio.create_task(asyncio.to_thread(process_incoming_dm_message, msg_ev))
    except Exception as e:
        print(f"Error reading webhook payload: {e}")

    return JSONResponse(status_code=200, content={"status": "EVENT_RECEIVED"})


# --- Login Terpadu Meta (Facebook Login for Business) — infra sendiri ---
# App ID + Config ID berasal dari aplikasi PushDm Studio (bukan rahasia).
META_APP_ID = os.getenv("PUSHDM_META_APP_ID", "1393954432560968")
META_CONFIG_ID = os.getenv("PUSHDM_META_CONFIG_ID", "2937216566632622")
META_STATE_COOKIE = "pushdm_meta_state"


def _meta_redirect_uri() -> str:
    v = os.getenv("PUSHDM_META_REDIRECT_URI", "").strip()
    if v:
        return v
    try:
        return pathlib.Path("/opt/data/work/pushchat-staging/meta_redirect_uri.txt").read_text().strip()
    except Exception:
        return "https://pushdm.biz.id/auth/callback"


def _meta_app_secret() -> str:
    v = os.getenv("PUSHDM_META_APP_SECRET", "").strip()
    if v:
        return v
    try:
        return pathlib.Path("/opt/data/work/pushchat-staging/meta_app_secret.txt").read_text().strip()
    except Exception:
        return ""


def _meta_page(title: str, msg: str, ok: bool) -> HTMLResponse:
    color = "#10b981" if ok else "#f59e0b"
    html = f"""<!DOCTYPE html>
<html><head><title>{title}</title>
<style>body {{ background:#09090b; color:{color}; font-family:sans-serif; display:flex; align-items:center; justify-content:center; height:100vh; margin:0; }}
.box {{ background:#18181b; border:1px solid #27272a; border-radius:12px; padding:32px; max-width:480px; text-align:center; }}
p {{ color:#a1a1aa; font-size:14px; line-height:1.6; }}
a {{ display:inline-block; margin-top:16px; background:#1877f2; color:#fff; text-decoration:none; padding:10px 22px; border-radius:8px; font-size:14px; }}</style>
</head><body><div class="box"><h2>{title}</h2><p>{msg}</p><a href="/app#accounts">Kembali ke Dashboard</a></div></body></html>"""
    return HTMLResponse(content=html, status_code=200 if ok else 400)


@app.get("/auth/meta/connect")
def meta_connect():
    """Mulai Login Terpadu Meta: buat state anti-CSRF (cookie), lalu arahkan
    ke dialog Facebook Login for Business milik PushDm Studio."""
    import urllib.parse as _up
    state = secrets.token_urlsafe(24)
    params = _up.urlencode({
        "client_id": META_APP_ID,
        "config_id": META_CONFIG_ID,
        "redirect_uri": _meta_redirect_uri(),
        "response_type": "code",
        "override_default_response_type": "true",
        "state": state,
    })
    resp = RedirectResponse(url="https://www.facebook.com/dialog/oauth?" + params, status_code=302)
    resp.set_cookie(META_STATE_COOKIE, state, max_age=600, httponly=True, samesite="lax", secure=True)
    return resp



@app.get("/sitemap.xml")
def sitemap_xml():
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://pushdm.biz.id/</loc><lastmod>2026-12-06</lastmod><priority>1.0</priority></url>
  <url><loc>https://pushdm.biz.id/privacy</loc><lastmod>2026-12-06</lastmod><priority>0.4</priority></url>
  <url><loc>https://pushdm.biz.id/terms</loc><lastmod>2026-12-06</lastmod><priority>0.4</priority></url>
  <url><loc>https://pushdm.biz.id/data-deletion</loc><lastmod>2026-12-06</lastmod><priority>0.3</priority></url>
</urlset>"""
    return Response(content=xml, media_type="application/xml")


# OAuth Callback Meta Facebook Login for Business
@app.get("/auth/callback")
def meta_oauth_callback(
    request: Request,
    code: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    error: Optional[str] = Query(None),
    error_description: Optional[str] = Query(None)
):
    if error:
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Meta Authorization Failed</title>
            <style>
                body {{ background: #09090b; color: #f43f5e; font-family: sans-serif; display: flex; align-items: center; justify-content: center; height: 100vh; margin: 0; }}
                .box {{ background: #18181b; border: 1px solid #27272a; border-radius: 12px; padding: 32px; max-width: 480px; text-align: center; }}
                h2 {{ margin-top: 0; }}
                p {{ color: #a1a1aa; font-size: 14px; line-height: 1.5; }}
                a {{ display: inline-block; margin-top: 20px; background: #27272a; color: #fff; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-size: 13px; }}
            </style>
        </head>
        <body>
            <div class="box">
                <h2>Authorization Cancelled or Failed</h2>
                <p>{error_description or error}</p>
                <a href="/login">Back to PushDM</a>
            </div>
        </body>
        </html>
        """
        return HTMLResponse(content=html_content, status_code=400)
        
    # --- Alur asli: verifikasi state, lalu tukar code -> token ---
    expected_state = request.cookies.get(META_STATE_COOKIE, "")
    if not state or not expected_state or not secrets.compare_digest(state, expected_state):
        return _meta_page("State Tidak Cocok", "Parameter state tidak cocok dengan sesi koneksi. Demi keamanan, koneksi dibatalkan. Mulai lagi dari dashboard.", False)
    if not code:
        return _meta_page("Kode Tidak Diterima", "Facebook tidak mengirim kode otorisasi. Coba hubungkan lagi dari dashboard.", False)
    app_secret = _meta_app_secret()
    if not app_secret:
        return _meta_page(
            "Kode Diterima — Menunggu App Secret",
            "Kode otorisasi dari Facebook sudah diterima dan state terverifikasi. Namun App Secret PushDm Studio belum terpasang di server staging ini, jadi pertukaran token BELUM dijalankan dan akun belum terhubung. Pasang App Secret untuk menyelesaikan koneksi.",
            True,
        )
    import urllib.request as _ur
    import urllib.parse as _up
    try:
        form = _up.urlencode({
            "client_id": META_APP_ID,
            "client_secret": app_secret,
            "redirect_uri": _meta_redirect_uri(),
            "code": code,
        }).encode()
        req = _ur.Request("https://graph.facebook.com/v27.0/oauth/access_token", data=form, method="POST")
        with _ur.urlopen(req, timeout=20) as r:
            token_data = json.loads(r.read().decode())
        access_token = token_data.get("access_token", "")
        if not access_token:
            raise ValueError("access_token kosong dari Meta")
        me_req = _ur.Request("https://graph.facebook.com/v27.0/me?fields=id,name&access_token=" + _up.quote(access_token))
        with _ur.urlopen(me_req, timeout=20) as r:
            me = json.loads(r.read().decode())
    except Exception as e:
        return _meta_page("Pertukaran Token Gagal", f"Meta menolak pertukaran kode: {e}", False)
    # Resolusi Halaman Facebook + akun Instagram tertaut (best-effort)
    ig_info = {}
    try:
        acc_req = _ur.Request("https://graph.facebook.com/v27.0/me/accounts?fields=id,name,instagram_business_account{id,username}&access_token=" + _up.quote(access_token))
        with _ur.urlopen(acc_req, timeout=20) as r:
            acc_data = json.loads(r.read().decode())
        for pg in acc_data.get("data", []):
            iba = pg.get("instagram_business_account") or {}
            if iba.get("id"):
                ig_info = {"page_id": pg.get("id"), "page_name": pg.get("name"), "ig_id": iba.get("id"), "ig_username": iba.get("username")}
                break
    except Exception as e:
        print(f"Meta IG resolve error: {e}")
    # Simpan token di berkas 600 khusus server staging (tidak masuk repo)
    try:
        tok_path = pathlib.Path("/opt/data/work/pushchat-staging/meta_tokens.json")
        store = {}
        if tok_path.exists():
            store = json.loads(tok_path.read_text())
        store[str(me.get("id", ""))] = {"access_token": access_token, "name": me.get("name", ""), "token_type": token_data.get("token_type", ""), "expires_in": token_data.get("expires_in", 0)}
        tok_path.write_text(json.dumps(store))
        tok_path.chmod(0o600)
        with open("/opt/data/work/pushchat-staging/meta_connections.jsonl", "a") as fh:
            fh.write(json.dumps({"fb_user_id": me.get("id", ""), "name": me.get("name", ""), "connected_at": __import__("datetime").datetime.utcnow().isoformat() + "Z", **ig_info}) + "\n")
    except Exception as e:
        print(f"Meta connect store error: {e}")
    ig_note = f" Instagram terhubung: @{ig_info.get('ig_username')}." if ig_info.get("ig_username") else ""
    return _meta_page("Instagram Terhubung", f"Akun Facebook {me.get('name', '')} berhasil terhubung ke PushDM (staging).{ig_note} Token tersimpan aman di server.", True)

# Shared Balance API
@app.get("/api/v1/tenant/{tenant_id}/balance")
def check_shared_balance(tenant_id: str):
    balance = get_tenant_balance(tenant_id)
    return {
        "tenant_id": tenant_id,
        "shared_pushnotif_credits": balance,
        "unit_rate_dm": 1
    }
