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
    get_dispatch_stats,
    deduct_credit_for_dm,
    list_rules,
    create_rule,
    toggle_rule,
    delete_rule,
    get_billing_state,
    create_billing_payment,
    attach_gateway_payment,
    set_billing_payment_status,
    get_billing_payment,
    find_payment_for_webhook,
    mark_payment_paid,
    pay_subscription_with_wallet,
    list_billing_payments,
    BILLING_PLANS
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
@app.get("/login.html")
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
    billing_applied = False
    if event.get("type") == "payment.paid":
        try:
            data = event.get("data") or {}
            pay = find_payment_for_webhook(
                reference=data.get("reference") or "",
                gateway_ref=data.get("id") or "",
            )
            if pay:
                billing_applied = mark_payment_paid(pay["id"])
        except Exception as e:
            print(f"Doit billing activation error: {e}")
    return {"status": "ok", "billing_applied": billing_applied, **result}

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
    raw_body = await request.body()
    # Verifikasi tanda tangan Meta: header X-Hub-Signature-256 harus sama
    # dengan "sha256=" + HMAC-SHA256(raw body, App Secret), dibandingkan
    # secara constant-time. Event tanpa tanda tangan sah ditolak 403 dan
    # tidak dicatat/diproses sama sekali.
    sig_header = request.headers.get("x-hub-signature-256", "")
    app_secret = _meta_app_secret()
    expected_sig = ""
    if app_secret:
        expected_sig = "sha256=" + hmac.new(
            app_secret.encode("utf-8"), raw_body, hashlib.sha256
        ).hexdigest()
    if not expected_sig or not hmac.compare_digest(sig_header, expected_sig):
        raise HTTPException(status_code=403, detail="Invalid webhook signature")
    try:
        payload = json.loads(raw_body.decode("utf-8"))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON body")
    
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


_META_BADGES = {
    "success": ("TERHUBUNG", "#ECFDF5", "#A7F3D0", "#059669"),
    "cancel": ("DIBATALKAN", "#F4F4F5", "#E4E4E7", "#52525B"),
    "error": ("BELUM BERHASIL", "#FFFBEB", "#FDE68A", "#B45309"),
}

_META_ICON_BG = {
    "success": ("#ECFDF5", "#A7F3D0"),
    "cancel": ("#F4F4F5", "#E4E4E7"),
    "error": ("#FFFBEB", "#FDE68A"),
}

_META_ICONS = {
    "success": '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8.4 12.3 2.5 2.5 4.7-5.3"/></svg>',
    "cancel": '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#71717A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 12h8"/></svg>',
    "error": '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#D97706" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/><path d="M12 9v4"/><path d="M12 17h.01"/></svg>',
}


def _meta_result_page(kind: str, title: str, message: str, status_code: int,
                      fb_name: str = "", ig_username: str = "", page_name: str = "") -> HTMLResponse:
    """Halaman hasil koneksi Meta (sukses, batal, error) bermerek PushDM.

    Murni presentasi, tidak ada logika koneksi di sini. Nilai identitas yang
    berasal dari Meta selalu di-escape sebelum ditampilkan.
    """
    import html as _h

    badge_text, badge_bg, badge_border, badge_color = _META_BADGES.get(kind, _META_BADGES["error"])
    icon_bg, icon_border = _META_ICON_BG.get(kind, _META_ICON_BG["error"])
    icon = _META_ICONS.get(kind, _META_ICONS["error"])

    rows = ""
    if fb_name:
        rows += f'<div class="id-row"><span class="id-label">Akun Facebook</span><span class="id-value">{_h.escape(fb_name)}</span></div>'
    if page_name:
        rows += f'<div class="id-row"><span class="id-label">Halaman</span><span class="id-value">{_h.escape(page_name)}</span></div>'
    if ig_username:
        rows += f'<div class="id-row"><span class="id-label">Instagram</span><span class="id-value">@{_h.escape(ig_username)}</span></div>'
    identity = f'<div class="identity">{rows}</div>' if rows else ""

    if kind == "success":
        actions = '<a class="btn btn-primary" href="/app#accounts">Kembali ke Dashboard</a>'
    else:
        actions = ('<a class="btn btn-primary" href="/auth/meta/connect">Coba Lagi</a>'
                   '<a class="btn btn-secondary" href="/app#accounts">Kembali ke Dashboard</a>')

    page = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__ - PushDM</title>
<link rel="icon" type="image/svg+xml" href="/static/brand/pushdm-icon-final.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root { --canvas:#FAFAFA; --surface:#FFFFFF; --subtle:#F8FAFC; --border:#E4E4E7; --border-hover:#D4D4D8; --main:#09090B; --muted:#71717A; --primary:#0F172A; --primary-hover:#1E293B; }
* { box-sizing:border-box; margin:0; padding:0; }
body { background:var(--canvas); color:var(--main); font-family:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; min-height:100vh; display:flex; align-items:center; justify-content:center; padding:24px 16px; position:relative; }
body::before { content:''; position:fixed; inset:0; background-image:linear-gradient(to right,#E4E4E7 1px,transparent 1px),linear-gradient(to bottom,#E4E4E7 1px,transparent 1px); background-size:48px 48px; opacity:.35; pointer-events:none; }
.card { position:relative; width:100%; max-width:440px; background:var(--surface); border:1px solid var(--border); border-radius:16px; box-shadow:0 25px 60px -15px rgba(0,0,0,.1); padding:36px 36px 28px; text-align:center; }
.brand { display:flex; align-items:center; justify-content:center; gap:10px; margin-bottom:28px; }
.brand img { width:28px; height:28px; }
.brand span { font-size:1.125rem; font-weight:700; letter-spacing:-.02em; }
.icon-badge { width:64px; height:64px; margin:0 auto 18px; border-radius:50%; display:flex; align-items:center; justify-content:center; background:__ICON_BG__; border:1px solid __ICON_BORDER__; }
.pill { display:inline-block; font-size:.6875rem; font-weight:700; letter-spacing:.08em; padding:4px 10px; border-radius:4px; background:__BADGE_BG__; border:1px solid __BADGE_BORDER__; color:__BADGE_COLOR__; margin-bottom:14px; }
h1 { font-size:1.375rem; font-weight:700; letter-spacing:-.02em; line-height:1.3; margin-bottom:10px; }
.msg { font-size:.9375rem; line-height:1.65; color:var(--muted); }
.identity { margin-top:20px; background:var(--subtle); border:1px solid var(--border); border-radius:12px; padding:6px 16px; text-align:left; }
.id-row { display:flex; justify-content:space-between; align-items:center; gap:16px; padding:10px 0; border-bottom:1px solid var(--border); }
.id-row:last-child { border-bottom:none; }
.id-label { font-size:.8125rem; font-weight:500; color:var(--muted); white-space:nowrap; }
.id-value { font-size:.875rem; font-weight:600; color:var(--main); text-align:right; word-break:break-word; }
.actions { margin-top:26px; display:flex; gap:10px; justify-content:center; }
.btn { display:inline-block; text-decoration:none; font-size:.875rem; font-weight:600; padding:11px 20px; border-radius:8px; transition:background .15s ease,border-color .15s ease; }
.btn-primary { background:var(--primary); color:#fff; }
.btn-primary:hover { background:var(--primary-hover); }
.btn-secondary { background:var(--surface); color:var(--main); border:1px solid var(--border); }
.btn-secondary:hover { border-color:var(--border-hover); }
.foot { margin-top:24px; font-size:.75rem; color:#A1A1AA; }
@media (max-width:480px) { .card { padding:28px 22px 24px; } .actions { flex-direction:column; } .btn { width:100%; text-align:center; } }
</style>
</head>
<body>
<main class="card">
  <div class="brand"><img src="/static/brand/pushdm-icon-final.svg" alt="PushDM" width="28" height="28"><span>PushDM</span></div>
  <div class="icon-badge">__ICON__</div>
  <div><span class="pill">__BADGE_TEXT__</span></div>
  <h1>__TITLE__</h1>
  <p class="msg">__MESSAGE__</p>
  __IDENTITY__
  <div class="actions">__ACTIONS__</div>
  <p class="foot">&copy; 2026 Aarsy Digital Media</p>
</main>
</body>
</html>"""
    page = (page.replace("__TITLE__", _h.escape(title))
                .replace("__MESSAGE__", _h.escape(message))
                .replace("__ICON__", icon)
                .replace("__ICON_BG__", icon_bg)
                .replace("__ICON_BORDER__", icon_border)
                .replace("__BADGE_TEXT__", badge_text)
                .replace("__BADGE_BG__", badge_bg)
                .replace("__BADGE_BORDER__", badge_border)
                .replace("__BADGE_COLOR__", badge_color)
                .replace("__IDENTITY__", identity)
                .replace("__ACTIONS__", actions))
    return HTMLResponse(content=page, status_code=status_code)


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
        # Facebook mengirim parameter error (mis. access_denied saat pengguna
        # membatalkan di dialog Facebook). Tampilkan halaman batal yang ramah
        # dengan status 200; teks error mentah dari Facebook hanya dicatat di
        # log server, tidak ditampilkan ke pengguna.
        print(f"Meta callback dibatalkan/error dari Facebook: {error} / {error_description or ''}")
        return _meta_result_page(
            "cancel",
            "Koneksi Dibatalkan",
            "Kamu membatalkan proses koneksi di Facebook, jadi akunmu belum terhubung. Tidak ada perubahan apa pun pada akun Facebook atau Instagram kamu.",
            200,
        )

    # --- Alur asli: verifikasi state, lalu tukar code -> token ---
    expected_state = request.cookies.get(META_STATE_COOKIE, "")
    if not state or not expected_state or not secrets.compare_digest(state, expected_state):
        return _meta_result_page("error", "Sesi Koneksi Tidak Cocok", "Sesi koneksi tidak cocok atau sudah kedaluwarsa. Demi keamanan, proses dihentikan sebelum akun terhubung. Silakan mulai lagi dari dashboard.", 400)
    if not code:
        return _meta_result_page("error", "Kode Otorisasi Tidak Diterima", "Facebook tidak mengirimkan kode otorisasi, jadi akunmu belum terhubung. Silakan coba hubungkan lagi.", 400)
    app_secret = _meta_app_secret()
    if not app_secret:
        return _meta_result_page(
            "error",
            "Koneksi Belum Selesai",
            "Kode otorisasi dari Facebook sudah diterima, tetapi koneksi belum bisa diselesaikan karena konfigurasi di server PushDM belum lengkap. Akunmu belum terhubung. Silakan coba lagi nanti.",
            200,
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
        print(f"Meta token exchange error: {e}")
        return _meta_result_page("error", "Pertukaran Kode Gagal", "Facebook menolak kode otorisasi, atau kode sudah kedaluwarsa. Akunmu belum terhubung. Silakan coba hubungkan lagi dari awal.", 400)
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
    return _meta_result_page(
        "success",
        "Instagram Terhubung",
        "Akunmu berhasil terhubung ke PushDM (staging). Token akses tersimpan aman di server PushDM. Kamu bisa mulai mengatur otomasi DM dari dashboard.",
        200,
        fb_name=me.get("name", ""),
        ig_username=ig_info.get("ig_username", ""),
        page_name=ig_info.get("page_name", ""),
    )

# --- Jembatan penautan akun Meta (staging) ---
# Resolusi akun Instagram dari koneksi Login Terpadu yang tersimpan, agar
# dashboard menampilkan data asli (bukan contoh statis). Hanya panggilan
# GET ke Graph API; nilai token tidak pernah dikembalikan ke klien.
META_TOKENS_PATH = pathlib.Path("/opt/data/work/pushchat-staging/meta_tokens.json")
META_RESOLVED_PATH = pathlib.Path("/opt/data/work/pushchat-staging/meta_resolved_accounts.json")


def _load_resolved_accounts_store():
    try:
        data = json.loads(META_RESOLVED_PATH.read_text())
        if isinstance(data, dict) and isinstance(data.get("accounts"), list):
            return data
    except Exception:
        pass
    return {"accounts": [], "webhook_fields": [], "updated_at": ""}


def _save_resolved_accounts_store(payload):
    try:
        META_RESOLVED_PATH.write_text(json.dumps(payload, indent=1))
        META_RESOLVED_PATH.chmod(0o600)
    except Exception as e:
        print(f"Meta resolved store write error: {e}")


def _graph_get_json(path, access_token, fields=None):
    import urllib.request as _ur
    import urllib.parse as _up
    params = {"access_token": access_token}
    if fields:
        params["fields"] = fields
    req = _ur.Request("https://graph.facebook.com/v27.0" + path + "?" + _up.urlencode(params))
    with _ur.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def _meta_webhook_fields():
    """Kolom langganan webhook tingkat aplikasi (objek instagram), dari Graph API."""
    secret = _meta_app_secret()
    if not secret:
        return []
    try:
        data = _graph_get_json(f"/{META_APP_ID}/subscriptions", f"{META_APP_ID}|{secret}")
        for sub in data.get("data", []):
            if sub.get("object") == "instagram" and sub.get("active"):
                return [f.get("name") for f in sub.get("fields", []) if f.get("name")]
    except Exception as e:
        print(f"Meta subscriptions read error: {e}")
    return []


def _resolve_meta_connected_accounts():
    """Resolusi akun IG tertaut dari token system user tersimpan.

    Jalur bukti: GET /{fb_user_id}/assigned_instagram_accounts (aset yang
    di-assign ke system user di Business Settings), dicocokkan dengan
    GET /{fb_user_id}/assigned_pages untuk halaman tertaut. Mengembalikan
    payload store terbaru dan menyimpannya; melempar exception bila
    resolusi gagal total agar pemanggil bisa jatuh ke cache.
    """
    store = {}
    if META_TOKENS_PATH.exists():
        store = json.loads(META_TOKENS_PATH.read_text())
    accounts = []
    resolved_any = False
    for fb_user_id, entry in (store or {}).items():
        token = (entry or {}).get("access_token") or ""
        if not token:
            continue
        pages = []
        try:
            pdata = _graph_get_json(
                f"/{fb_user_id}/assigned_pages", token,
                fields="id,name,instagram_business_account{id,username}")
            pages = pdata.get("data", []) or []
        except Exception:
            pages = []
        data = _graph_get_json(
            f"/{fb_user_id}/assigned_instagram_accounts", token,
            fields="id,username,name")
        resolved_any = True
        for ig in data.get("data", []) or []:
            page_id, page_name = None, None
            for pg in pages:
                iba = pg.get("instagram_business_account") or {}
                if iba.get("id") == ig.get("id"):
                    page_id, page_name = pg.get("id"), pg.get("name")
                    break
            accounts.append({
                "ig_id": ig.get("id"),
                "username": ig.get("username"),
                "name": ig.get("name"),
                "page_id": page_id,
                "page_name": page_name,
                "fb_user_id": fb_user_id,
                "connection_name": entry.get("name", ""),
                "token_stored": True,
            })
    if not resolved_any:
        raise RuntimeError("Tidak ada token koneksi Meta yang bisa dibaca.")
    payload = {
        "accounts": accounts,
        "webhook_fields": _meta_webhook_fields(),
        "updated_at": __import__("datetime").datetime.utcnow().isoformat() + "Z",
    }
    _save_resolved_accounts_store(payload)
    return payload


@app.get("/api/v1/meta/connected-accounts")
def meta_connected_accounts(request: Request):
    payload = _read_session(request)
    if not payload:
        raise HTTPException(status_code=401, detail="Belum masuk.")
    source = "live"
    try:
        data = _resolve_meta_connected_accounts()
    except Exception as e:
        print(f"Meta connected-accounts resolve error: {e}")
        data = _load_resolved_accounts_store()
        source = "cache"
    return {
        "status": "success",
        "source": source,
        "accounts": data.get("accounts", []),
        "webhook_fields": data.get("webhook_fields", []),
        "updated_at": data.get("updated_at", ""),
    }



class MetaDisconnectRequest(BaseModel):
    ig_id: str


@app.post("/api/v1/meta/disconnect")
def meta_disconnect(req: MetaDisconnectRequest, request: Request):
    """Putuskan koneksi akun Instagram (staging).

    Menghapus akun dari store resolusi; token pemilik di meta_tokens.json
    ikut dihapus hanya bila tidak ada akun lain yang memakai pemilik yang
    sama. Murni penghapusan di server PushDM (tanpa panggilan Graph API);
    peristiwa dicatat ke meta_connections.jsonl sebagai event disconnect.
    """
    payload = _read_session(request)
    if not payload:
        raise HTTPException(status_code=401, detail="Belum masuk.")
    ig_id = (req.ig_id or "").strip()
    if not ig_id:
        raise HTTPException(status_code=400, detail="ig_id wajib diisi.")
    store = _load_resolved_accounts_store()
    target = None
    remaining = []
    for acc in store.get("accounts", []):
        if target is None and str(acc.get("ig_id")) == ig_id:
            target = acc
        else:
            remaining.append(acc)
    if target is None:
        raise HTTPException(status_code=404, detail="Akun tidak ditemukan pada daftar terhubung.")
    owner_id = target.get("fb_user_id")
    store["accounts"] = remaining
    store["updated_at"] = __import__("datetime").datetime.utcnow().isoformat() + "Z"
    _save_resolved_accounts_store(store)
    token_removed = False
    if owner_id and not any(str(a.get("fb_user_id")) == str(owner_id) for a in remaining):
        try:
            tokens = {}
            if META_TOKENS_PATH.exists():
                tokens = json.loads(META_TOKENS_PATH.read_text())
            if owner_id in tokens:
                del tokens[owner_id]
                META_TOKENS_PATH.write_text(json.dumps(tokens, indent=1))
                META_TOKENS_PATH.chmod(0o600)
                token_removed = True
        except Exception as e:
            print(f"Meta disconnect token cleanup error: {e}")
    try:
        with open("/opt/data/work/pushchat-staging/meta_connections.jsonl", "a") as fh:
            fh.write(json.dumps({
                "event": "disconnect",
                "ig_id": target.get("ig_id"),
                "username": target.get("username"),
                "fb_user_id": owner_id,
                "token_removed": token_removed,
                "disconnected_at": __import__("datetime").datetime.utcnow().isoformat() + "Z",
            }) + "\n")
    except Exception as e:
        print(f"Meta disconnect audit log error: {e}")
    return {
        "status": "success",
        "disconnected": {"ig_id": target.get("ig_id"), "username": target.get("username")},
        "token_removed": token_removed,
    }


# Shared Balance API
@app.get("/api/v1/tenant/{tenant_id}/balance")
def check_shared_balance(tenant_id: str):
    balance = get_tenant_balance(tenant_id)
    return {
        "tenant_id": tenant_id,
        "shared_pushnotif_credits": balance,
        "unit_rate_dm": 1
    }


@app.get("/api/v1/tenant/{tenant_id}/dispatch-stats")
def tenant_dispatch_stats(tenant_id: str, request: Request):
    """Statistik pengiriman DM (dm_dispatch_logs) untuk kartu Overview.

    Baca-saja dan wajib sesi login, mengikuti pola endpoint
    connected-accounts. Tidak memuat data token apa pun.
    """
    payload = _read_session(request)
    if not payload:
        raise HTTPException(status_code=401, detail="Belum masuk.")
    stats = get_dispatch_stats(tenant_id)
    return {"status": "success", "tenant_id": tenant_id, **stats}


# --- Billing mandiri (Fase 2): dompet, QRIS Doit, langganan -------------------
class BillingTopupPayload(BaseModel):
    amount: int


class BillingSubscribePayload(BaseModel):
    plan: str
    method: str = "qris"


def _billing_owner(request: Request) -> str:
    payload = _read_session(request)
    if not payload:
        raise HTTPException(status_code=401, detail="Belum masuk.")
    return payload["uid"]


@app.get("/api/v1/billing/state")
def billing_state(request: Request):
    owner = _billing_owner(request)
    state = get_billing_state(owner)
    state["gateway_mode"] = doit_client.gateway_mode()
    state["plans"] = BILLING_PLANS
    return {"status": "success", **state}


@app.post("/api/v1/billing/topup")
def billing_topup(payload: BillingTopupPayload, request: Request):
    owner = _billing_owner(request)
    amount = int(payload.amount)
    if amount < 1000 or amount > 10000000 or amount % 1000 != 0:
        raise HTTPException(status_code=400, detail="Nominal top-up harus kelipatan Rp1.000 (minimum Rp1.000, maksimum Rp10.000.000).")
    if doit_client.gateway_mode() == "unconfigured":
        raise HTTPException(status_code=503, detail="gateway_unconfigured")
    payment = create_billing_payment(owner, "topup", "", amount, "qris")
    try:
        gw = doit_client.create_qris_payment(amount, payment["reference"] or payment["id"], {"purpose": "topup", "app": "pushdm"})
    except Exception as e:
        set_billing_payment_status(payment["id"], "failed")
        raise HTTPException(status_code=502, detail=f"gateway_error: {e}")
    attach_gateway_payment(payment["id"], gw.get("id"), gw.get("qr_content"), gw.get("hosted_url"), gw.get("total_amount") or amount)
    return {
        "status": "success",
        "payment_id": payment["id"],
        "reference": payment["reference"],
        "qr_content": gw.get("qr_content"),
        "hosted_url": gw.get("hosted_url"),
        "total_amount": gw.get("total_amount") or amount,
        "gateway_mode": doit_client.gateway_mode(),
    }


@app.post("/api/v1/billing/subscribe")
def billing_subscribe(payload: BillingSubscribePayload, request: Request):
    owner = _billing_owner(request)
    plan = payload.plan
    if plan not in BILLING_PLANS or BILLING_PLANS[plan] <= 0:
        raise HTTPException(status_code=400, detail="Paket tidak dikenal.")
    price = BILLING_PLANS[plan]
    if payload.method == "wallet":
        try:
            result = pay_subscription_with_wallet(owner, plan)
        except ValueError:
            raise HTTPException(status_code=400, detail="insufficient_balance")
        return {"status": "success", **result}
    if doit_client.gateway_mode() == "unconfigured":
        raise HTTPException(status_code=503, detail="gateway_unconfigured")
    payment = create_billing_payment(owner, "subscription", plan, price, "qris")
    try:
        gw = doit_client.create_qris_payment(price, payment["reference"] or payment["id"], {"purpose": "subscription", "plan": plan, "app": "pushdm"})
    except Exception as e:
        set_billing_payment_status(payment["id"], "failed")
        raise HTTPException(status_code=502, detail=f"gateway_error: {e}")
    attach_gateway_payment(payment["id"], gw.get("id"), gw.get("qr_content"), gw.get("hosted_url"), gw.get("total_amount") or price)
    return {
        "status": "success",
        "payment_id": payment["id"],
        "reference": payment["reference"],
        "qr_content": gw.get("qr_content"),
        "hosted_url": gw.get("hosted_url"),
        "total_amount": gw.get("total_amount") or price,
        "gateway_mode": doit_client.gateway_mode(),
    }


@app.get("/api/v1/billing/payments/{payment_id}")
def billing_payment_status(payment_id: str, request: Request):
    owner = _billing_owner(request)
    pay = get_billing_payment(payment_id)
    if not pay or pay["owner_id"] != owner:
        raise HTTPException(status_code=404, detail="Pembayaran tidak ditemukan.")
    return {
        "status": "success",
        "payment": {k: pay[k] for k in ("id", "reference", "purpose", "plan", "amount", "method", "status", "created_at", "paid_at")},
    }


@app.get("/api/v1/billing/payments")
def billing_payments_list(request: Request):
    owner = _billing_owner(request)
    items = list_billing_payments(owner)
    return {
        "status": "success",
        "payments": [
            {k: p[k] for k in ("id", "reference", "purpose", "plan", "amount", "method", "status", "created_at", "paid_at")}
            for p in items
        ],
    }


# --- Dokumen billing: statement & invoice (HTML siap cetak/PDF) --------------
import html as _html
from datetime import datetime as _dt


def _rp(n) -> str:
    return "Rp" + f"{int(n):,}".replace(",", ".")


def _doc_date(iso: str) -> str:
    try:
        dt = _dt.strptime(iso, "%Y-%m-%dT%H:%M:%SZ")
        return dt.strftime("%d %b %Y %H:%M") + " UTC"
    except Exception:
        return iso or "-"


_DOC_CSS = """
body { font-family: 'Segoe UI', Arial, sans-serif; color: #18181B; margin: 0; background: #F4F4F5; }
.sheet { max-width: 780px; margin: 24px auto; background: #FFFFFF; padding: 40px 44px; border-radius: 10px; box-shadow: 0 4px 24px rgba(0,0,0,0.08); }
.brand { display: flex; align-items: center; gap: 12px; }
.brand-mark { width: 40px; height: 40px; background: #09090B; color: #FFF; border-radius: 9px; display: flex; align-items: center; justify-content: center; font-size: 20px; font-weight: 700; }
.brand-name { font-size: 1.25rem; font-weight: 700; }
.brand-sub { font-size: 0.75rem; color: #71717A; }
h1.doc { font-size: 1.375rem; margin: 28px 0 4px 0; letter-spacing: 0.02em; }
.doc-sub { color: #71717A; font-size: 0.8125rem; margin-bottom: 20px; }
table.meta, table.items { width: 100%; border-collapse: collapse; font-size: 0.875rem; }
table.meta td { padding: 5px 0; vertical-align: top; }
table.meta td.k { color: #71717A; width: 170px; }
table.items th { background: #09090B; color: #FFF; text-align: left; padding: 10px 12px; font-weight: 600; }
table.items td { padding: 10px 12px; border-bottom: 1px solid #E4E4E7; }
table.items tr.total td { border-bottom: none; border-top: 2px solid #09090B; font-weight: 700; font-size: 1rem; }
.badge { display: inline-block; padding: 3px 10px; border-radius: 999px; font-size: 0.75rem; font-weight: 700; }
.badge-paid { background: #DCFCE7; color: #15803D; }
.badge-pending { background: #FEF3C7; color: #B45309; }
.badge-failed { background: #FEE2E2; color: #B91C1C; }
.note { margin-top: 22px; font-size: 0.8125rem; color: #71717A; line-height: 1.55; }
.footer { margin-top: 34px; padding-top: 14px; border-top: 1px solid #E4E4E7; font-size: 0.75rem; color: #A1A1AA; display: flex; justify-content: space-between; }
.print-btn { background: #09090B; color: #FFF; border: none; padding: 10px 18px; border-radius: 7px; font-size: 0.875rem; cursor: pointer; margin-bottom: 18px; }
@media print { body { background: #FFF; } .sheet { box-shadow: none; margin: 0; border-radius: 0; } .no-print { display: none; } }
"""


def _doc_shell(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><title>{_html.escape(title)}</title><style>{_DOC_CSS}</style></head>
<body><div class="sheet">
<button class="print-btn no-print" onclick="window.print()">Cetak / Simpan PDF</button>
<div class="brand"><div class="brand-mark">P</div><div><div class="brand-name">PushDM</div><div class="brand-sub">Aarsy Digital Media - pushdm.biz.id</div></div></div>
{body}
<div class="footer"><span>PushDM - Kelola semua sosmed di satu aplikasi</span><span>pushdm.biz.id</span></div>
</div></body></html>"""


def _status_badge(status: str) -> str:
    label = {"paid": "LUNAS", "pending": "MENUNGGU PEMBAYARAN", "failed": "GAGAL"}.get(status, status.upper())
    return f'<span class="badge badge-{status}">{label}</span>'


def _describe_payment_id(p: dict) -> str:
    if p["purpose"] == "topup":
        return "Top-Up Saldo Dompet Workspace"
    if p["purpose"] == "subscription":
        return f"Langganan PushDM {p['plan']} (30 hari)"
    return p["purpose"]


@app.get("/api/v1/billing/invoices/{payment_id}", response_class=HTMLResponse)
def billing_invoice_page(payment_id: str, request: Request):
    payload = _read_session(request)
    if not payload:
        raise HTTPException(status_code=401, detail="Belum masuk.")
    pay = get_billing_payment(payment_id)
    if not pay or pay["owner_id"] != payload["uid"]:
        raise HTTPException(status_code=404, detail="Invoice tidak ditemukan.")
    method_label = "Saldo Dompet Workspace" if pay["method"] == "wallet" else "QRIS"
    sandbox_note = ""
    if doit_client.gateway_mode() == "sandbox":
        sandbox_note = '<p class="note"><strong>Dokumen lingkungan uji coba (sandbox).</strong> Tidak ada dana nyata yang berpindah dalam transaksi ini.</p>'
    body = f"""
<h1 class="doc">INVOICE</h1>
<div class="doc-sub">Terima kasih atas pembayaran Anda.</div>
<table class="meta">
<tr><td class="k">Nomor Invoice</td><td><strong>{_html.escape(pay["reference"] or pay["id"])}</strong></td></tr>
<tr><td class="k">Tanggal Terbit</td><td>{_doc_date(pay["created_at"])}</td></tr>
<tr><td class="k">Tanggal Lunas</td><td>{_doc_date(pay["paid_at"]) if pay["paid_at"] else "-"}</td></tr>
<tr><td class="k">Status</td><td>{_status_badge(pay["status"])}</td></tr>
<tr><td class="k">Ditagihkan Kepada</td><td>{_html.escape(payload.get("name") or "-")}<br>{_html.escape(payload.get("email") or "")}</td></tr>
<tr><td class="k">Metode Pembayaran</td><td>{method_label}</td></tr>
</table>
<table class="items" style="margin-top:22px;">
<tr><th>Deskripsi</th><th style="text-align:right;">Jumlah</th></tr>
<tr><td>{_html.escape(_describe_payment_id(pay))}</td><td style="text-align:right;">{_rp(pay["amount"])}</td></tr>
<tr class="total"><td>Total</td><td style="text-align:right;">{_rp(pay["amount"])}</td></tr>
</table>
{sandbox_note}
<p class="note">Simpan invoice ini sebagai bukti pembayaran. Untuk pertanyaan mengenai tagihan ini, hubungi aarsydesign@gmail.com dengan menyebut nomor invoice di atas.</p>
"""
    return _doc_shell(f"Invoice {pay['reference'] or pay['id']} - PushDM", body)


@app.get("/api/v1/billing/statement", response_class=HTMLResponse)
def billing_statement_page(request: Request):
    payload = _read_session(request)
    if not payload:
        raise HTTPException(status_code=401, detail="Belum masuk.")
    items = list_billing_payments(payload["uid"], limit=200)
    rows = ""
    total_paid = 0
    for p in items:
        if p["status"] == "paid":
            total_paid += int(p["amount"])
        method_label = "Dompet" if p["method"] == "wallet" else "QRIS"
        rows += f"""<tr><td style="font-family:monospace;">{_html.escape(p["reference"] or p["id"])}</td><td>{_html.escape(_describe_payment_id(p))}</td><td>{method_label}</td><td>{_status_badge(p["status"])}</td><td>{_doc_date(p["created_at"])}</td><td style="text-align:right;">{_rp(p["amount"])}</td></tr>"""
    if not items:
        rows = '<tr><td colspan="6" style="text-align:center; color:#71717A;">Belum ada transaksi.</td></tr>'
    sandbox_note = ""
    if doit_client.gateway_mode() == "sandbox":
        sandbox_note = '<p class="note"><strong>Laporan lingkungan uji coba (sandbox).</strong> Angka dalam laporan ini bukan transaksi dana nyata.</p>'
    body = f"""
<h1 class="doc">LAPORAN TRANSAKSI</h1>
<div class="doc-sub">Ringkasan seluruh pembayaran akun Anda di PushDM.</div>
<table class="meta">
<tr><td class="k">Nama</td><td>{_html.escape(payload.get("name") or "-")}</td></tr>
<tr><td class="k">Email</td><td>{_html.escape(payload.get("email") or "")}</td></tr>
<tr><td class="k">Jumlah Transaksi</td><td>{len(items)}</td></tr>
<tr><td class="k">Total Lunas</td><td><strong>{_rp(total_paid)}</strong></td></tr>
</table>
<table class="items" style="margin-top:22px;">
<tr><th>Referensi</th><th>Deskripsi</th><th>Metode</th><th>Status</th><th>Tanggal</th><th style="text-align:right;">Jumlah</th></tr>
{rows}
</table>
{sandbox_note}
"""
    return _doc_shell("Laporan Transaksi - PushDM", body)
