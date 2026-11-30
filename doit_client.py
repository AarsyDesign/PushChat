"""
Utilitas webhook Doit.id (gateway pembayaran PushDM — Fase 2 billing mandiri).

Mode saat ini LOG-ONLY: webhook hanya dicatat ke database untuk observasi;
belum ada logika aktivasi langganan/pembayaran yang bergantung padanya.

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


def get_webhook_secret() -> str:
    return os.getenv("DOIT_WEBHOOK_SECRET", "").strip()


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
