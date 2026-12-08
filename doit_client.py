"""
Utilitas webhook Doit.id (gateway pembayaran PushDM — Fase 2 billing mandiri).

Webhook dicatat ke database untuk observasi; aktivasi billing atas event
payment.paid kini ditangani main.py lewat fungsi billing di database.py
(mark_payment_paid, idempoten). Modul ini juga klien API pembayaran Doit.

Secret webhook dibaca dari environment variable DOIT_WEBHOOK_SECRET
(signing secret dari portal Doit, menu Developer). Bila terisi, signature
wajib valid. Bila kosong, event tetap diterima & dicatat tanpa verifikasi
(keputusan sadar untuk fase log-only; aktifkan secret sebelum webhook ini
dipakai sebagai dasar keputusan billing).

Referensi skema: https://doit.id/docs/ bagian "Menerima webhook" dan
"Verifikasi signature":
- Payload: {"id": "evt_...", "type": "payment.paid", "created_at": "...",
  "data": { ...objek payment utuh... }}
- Header: PayBridge-Signature: t=<unix>,v1=<hex>
  v1 = HMAC-SHA256(signing secret, "<t>.<raw body>") dalam hex.
  Dokumentasi tidak menyebut toleransi timestamp, jadi tidak diterapkan.
"""
import hashlib
import hmac
import os
import pathlib

import requests


def get_webhook_secret() -> str:
    v = os.getenv("DOIT_WEBHOOK_SECRET", "").strip()
    if v:
        return v
    try:
        p = pathlib.Path(__file__).with_name("doit_webhook_secret.txt")
        if p.exists():
            return p.read_text(encoding="utf-8").strip()
    except Exception:
        pass
    return ""


def verify_webhook_signature(raw_body: bytes, signature_header: str, secret: str) -> bool:
    """
    Verifikasi header PayBridge-Signature: "t=<unix>,v1=<hex>".
    v1 adalah HMAC-SHA256 dari "<t>.<raw body>" dengan signing secret.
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
    expected = hmac.new(
        secret.encode("utf-8"),
        t.encode("utf-8") + b"." + raw_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, v1)


# --- Klien API pembayaran Doit ------------------------------------------------
# Environment ditentukan prefix kunci: pb_test_ = sandbox, pb_live_ = live.
# Base URL sama untuk keduanya (dokumentasi doit.id/docs).

DOIT_API_BASE = "https://pay.doit.id/v1"


def get_api_key() -> str:
    v = os.getenv("DOIT_API_KEY", "").strip()
    if v:
        return v
    try:
        p = pathlib.Path(__file__).with_name("doit_api_key.txt")
        if p.exists():
            return p.read_text(encoding="utf-8").strip()
    except Exception:
        pass
    return ""


def gateway_mode() -> str:
    key = get_api_key()
    if key.startswith("pb_test_"):
        return "sandbox"
    if key.startswith("pb_live_"):
        return "live"
    return "unconfigured"


def create_qris_payment(amount: int, reference: str, metadata: dict = None) -> dict:
    key = get_api_key()
    if not key:
        raise RuntimeError("gateway_unconfigured")
    resp = requests.post(
        DOIT_API_BASE + "/payments",
        json={
            "amount": int(amount),
            "rail": "qris",
            "reference": reference,
            "metadata": metadata or {},
        },
        headers={
            "Authorization": "Bearer " + key,
            "Idempotency-Key": reference,
            "Content-Type": "application/json",
        },
        timeout=25,
    )
    if resp.status_code not in (200, 201):
        raise RuntimeError(f"doit_create_failed:{resp.status_code}:{resp.text[:200]}")
    return resp.json()
