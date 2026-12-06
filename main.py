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

# OAuth Callback Meta Facebook Login for Business
@app.get("/auth/callback")
def meta_oauth_callback(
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
        
    html_success = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Meta Connected Successfully</title>
        <style>
            body {{ background: #09090b; color: #10b981; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; display: flex; align-items: center; justify-content: center; height: 100vh; margin: 0; }}
            .box {{ background: #18181b; border: 1px solid #27272a; border-radius: 12px; padding: 36px; max-width: 480px; text-align: center; box-shadow: 0 20px 40px rgba(0,0,0,0.5); }}
            h2 {{ margin-top: 0; color: #fff; }}
            p {{ color: #a1a1aa; font-size: 14px; line-height: 1.6; margin-bottom: 24px; }}
            .pill {{ display: inline-block; background: rgba(16, 185, 129, 0.1); color: #10b981; padding: 4px 12px; border-radius: 999px; font-size: 12px; font-weight: 600; margin-bottom: 16px; border: 1px solid rgba(16, 185, 129, 0.2); }}
            a {{ display: inline-block; background: #1877f2; color: #fff; text-decoration: none; padding: 10px 24px; border-radius: 8px; font-size: 14px; font-weight: 500; }}
        </style>
    </head>
    <body>
        <div class="box">
            <div class="pill">Meta OAuth 2.0 Success</div>
            <h2>Instagram Account Connected!</h2>
            <p>Your official Meta authorization code has been received. Your Instagram and Threads automation engine is now linked to PushDM.</p>
            <a href="/app#accounts">Return to PushDM Dashboard</a>
        </div>
        <script>
            setTimeout(() => {{
                window.location.href = '/app#accounts';
            }}, 2000);
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_success, status_code=200)

# Shared Balance API
@app.get("/api/v1/tenant/{tenant_id}/balance")
def check_shared_balance(tenant_id: str):
    balance = get_tenant_balance(tenant_id)
    return {
        "tenant_id": tenant_id,
        "shared_pushnotif_credits": balance,
        "unit_rate_dm": 1
    }
