"""
Client tipis untuk Tebar API (https://api.tebar.app) + utilitas webhook.

Dipakai oleh PushChat sebagai lapisan eksekusi (mesin DM) via Tebar.
API key dibaca dari environment variable TEBAR_API_KEY dan secret webhook
dari TEBAR_WEBHOOK_SECRET. Keduanya opsional: bila kosong, mode Tebar
nonaktif dan fitur lama PushChat tetap berjalan normal.

Referensi skema: docs.tebar.app (Create a DM automation, Webhooks).
"""
import hashlib
import hmac
import os
import time

import httpx

TEBAR_API_BASE = os.getenv("TEBAR_API_BASE", "https://api.tebar.app")


def get_api_key() -> str:
    return os.getenv("TEBAR_API_KEY", "").strip()


def get_webhook_secret() -> str:
    return os.getenv("TEBAR_WEBHOOK_SECRET", "").strip()


def is_configured() -> bool:
    """True bila API key Tebar tersedia (mode Tebar aktif)."""
    return bool(get_api_key())


class TebarError(Exception):
    """Error dari Tebar API (HTTP >= 400 atau kegagalan jaringan)."""


class TebarClient:
    def __init__(self, api_key: str = None, base_url: str = None, timeout: float = 15.0, transport=None):
        self.api_key = get_api_key() if api_key is None else api_key
        self.base_url = (base_url or TEBAR_API_BASE).rstrip("/")
        self.timeout = timeout
        self._transport = transport  # untuk test (httpx.MockTransport)

    def _request(self, method: str, path: str, json_body: dict = None) -> dict:
        if not self.api_key:
            raise TebarError("TEBAR_API_KEY belum diisi")
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        try:
            with httpx.Client(timeout=self.timeout, transport=self._transport) as client:
                resp = client.request(method, self.base_url + path, json=json_body, headers=headers)
        except httpx.HTTPError as e:
            raise TebarError(f"Gagal menghubungi Tebar API: {e}") from e
        if resp.status_code >= 400:
            raise TebarError(f"Tebar API {method} {path} -> HTTP {resp.status_code}: {resp.text[:300]}")
        if not resp.content:
            return {}
        try:
            return resp.json()
        except ValueError:
            return {}

    # --- Read ---
    def list_accounts(self) -> dict:
        return self._request("GET", "/v1/accounts")

    def list_profiles(self) -> dict:
        return self._request("GET", "/v1/profiles")

    def list_automations(self, **params) -> dict:
        qs = ""
        if params:
            from urllib.parse import urlencode
            qs = "?" + urlencode(params)
        return self._request("GET", "/v1/automations" + qs)

    def get_automation(self, automation_id: str) -> dict:
        return self._request("GET", f"/v1/automations/{automation_id}")

    # --- Write ---
    def create_automation(self, payload: dict) -> dict:
        return self._request("POST", "/v1/automations", json_body=payload)

    def update_automation(self, automation_id: str, patch: dict) -> dict:
        return self._request("PATCH", f"/v1/automations/{automation_id}", json_body=patch)

    def delete_automation(self, automation_id: str) -> dict:
        return self._request("DELETE", f"/v1/automations/{automation_id}")


def build_automation_payload(rule: dict, account_id: str) -> dict:
    """
    Petakan satu rule PushChat (baris auto_dm_rules) ke payload
    POST /v1/automations Tebar dengan kind comment_to_dm.

    Pemetaan:
    - trigger_keywords (comma-separated) -> trigger.keywords + match "contains";
      bila kosong -> match "any" (semua komentar).
    - reply_dm_text -> actions.message.text
    - button_label + button_url -> actions.message.buttons[0] (web_url)
    - reply_public_comment -> actions.public_replies[0]
    - require_follow -> actions.follow_gate (Follow-Gate Tebar)
    - is_active -> enabled
    """
    keywords = [k.strip() for k in (rule.get("trigger_keywords") or "").split(",") if k.strip()]
    if keywords:
        trigger = {"scope": "any", "keywords": keywords, "match": "contains"}
    else:
        trigger = {"scope": "any", "keywords": [], "match": "any"}

    message = {"text": rule.get("reply_dm_text") or ""}
    label = (rule.get("button_label") or "").strip()
    url = (rule.get("button_url") or "").strip()
    if label and url:
        message["buttons"] = [{"type": "web_url", "title": label, "url": url}]

    actions = {"message": message}

    public_reply = (rule.get("reply_public_comment") or "").strip()
    if public_reply:
        actions["public_replies"] = [public_reply]

    if rule.get("require_follow"):
        actions["follow_gate"] = {
            "ask_text": "Halo kak! Follow akun kami dulu ya, lalu tap tombol di bawah ini biar link-nya terkirim.",
            "button_title": "Sudah Follow",
            "retry_text": "Sepertinya kakak belum follow nih. Follow dulu ya, lalu tap tombolnya lagi.",
        }

    return {
        "account_id": account_id,
        "kind": "comment_to_dm",
        "name": (rule.get("rule_name") or "PushDM Rule")[:100],
        "enabled": bool(rule.get("is_active", 1)),
        "trigger": trigger,
        "actions": actions,
        "once_per_person": True,
    }


def verify_webhook_signature(raw_body: bytes, signature_header: str, secret: str,
                             now: float = None, tolerance_seconds: int = 300) -> bool:
    """
    Verifikasi header Tebar-Signature: "t=<unix>,v1=<hex>".
    v1 adalah HMAC-SHA256 dari "<t>.<raw body>" dengan secret endpoint.
    Ditolak bila timestamp lebih dari 5 menit dari jam server.
    """
    if not secret or not signature_header:
        return False
    parts = {}
    for chunk in signature_header.split(","):
        if "=" in chunk:
            k, v = chunk.split("=", 1)
            parts[k.strip()] = v.strip()
    t = parts.get("t")
    v1 = parts.get("v1")
    if not t or not v1:
        return False
    try:
        ts = int(t)
    except (TypeError, ValueError):
        return False
    current = time.time() if now is None else now
    if abs(current - ts) > tolerance_seconds:
        return False
    expected = hmac.new(
        secret.encode("utf-8"),
        t.encode("utf-8") + b"." + raw_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, v1)
