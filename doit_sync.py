"""
Penanganan event webhook Doit.id — MODE LOG-ONLY.

Event hanya dicatat ke tabel doit_webhook_events (idempoten per id event).
Tidak ada logika aktivasi langganan, pembayaran, atau perubahan status
tenant apa pun di sini; itu pekerjaan Fase 2 lanjutan setelah pola event
nyata teramati dari log ini.
"""
import uuid

import database


def handle_webhook_event(event: dict, raw_payload: str = None, signature_valid=None) -> dict:
    """
    Catat satu event webhook Doit. Idempoten: event dengan `id` yang sama
    hanya tercatat sekali (pengiriman ulang dijawab 'duplicate').

    signature_valid: True/False bila DOIT_WEBHOOK_SECRET terisi dan signature
    sudah diverifikasi pemanggil; None bila tidak diverifikasi (secret kosong).
    """
    event_id = event.get("id") or f"evt_local_{uuid.uuid4().hex[:16]}"
    event_type = event.get("type") or ""
    data = event.get("data") or {}

    inserted = database.record_doit_event(
        event_id, event_type, data,
        payload_raw=raw_payload,
        signature_valid=signature_valid,
    )
    if not inserted:
        return {"duplicate": True}
    return {"recorded": True, "event_type": event_type}
