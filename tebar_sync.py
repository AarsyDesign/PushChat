"""
Sinkronisasi rule PushChat -> automation Tebar + penanganan webhook Tebar.

Semua fungsi di sini best-effort: bila Tebar belum dikonfigurasi
(TEBAR_API_KEY kosong) atau tenant belum ditautkan ke akun Tebar,
fungsi langsung kembali tanpa mengganggu alur utama PushChat.
"""
import database
import tebar_client


def _log(msg: str):
    print(f"[tebar_sync] {msg}")


def sync_rule_created(rule_id: str, tenant_id: str):
    """Cerminkan rule baru ke Tebar (dipanggil setelah rule tersimpan lokal)."""
    if not tebar_client.is_configured():
        return
    rule = database.get_rule(rule_id, tenant_id)
    if not rule:
        return
    if rule.get("tebar_automation_id"):
        return
    link = database.get_tebar_link_by_tenant(tenant_id)
    if not link:
        _log(f"tenant {tenant_id} belum ditautkan ke akun Tebar, rule {rule_id} dilewati")
        return
    payload = tebar_client.build_automation_payload(rule, link["tebar_account_id"])
    try:
        resp = tebar_client.TebarClient().create_automation(payload)
        database.set_rule_tebar_automation(rule_id, resp.get("id"), None)
        _log(f"rule {rule_id} -> automation Tebar {resp.get('id')}")
    except Exception as e:
        database.set_rule_tebar_automation(rule_id, None, str(e))
        _log(f"gagal membuat automation untuk rule {rule_id}: {e}")


def sync_rule_toggled(rule_id: str, tenant_id: str, new_state):
    """Cerminkan perubahan on/off rule ke automation Tebar."""
    if not tebar_client.is_configured():
        return
    rule = database.get_rule(rule_id, tenant_id)
    if not rule:
        return
    automation_id = rule.get("tebar_automation_id")
    if not automation_id:
        # Belum pernah tercermin; bila sekarang diaktifkan, buat automation-nya.
        if new_state:
            sync_rule_created(rule_id, tenant_id)
        return
    try:
        tebar_client.TebarClient().update_automation(automation_id, {"enabled": bool(new_state)})
        database.set_rule_tebar_automation(rule_id, automation_id, None)
    except Exception as e:
        database.set_rule_tebar_automation(rule_id, automation_id, str(e))
        _log(f"gagal toggle automation {automation_id}: {e}")


def sync_rule_deleted(rule_id: str, tenant_id: str):
    """Hapus automation Tebar milik rule (dipanggil SEBELUM rule dihapus lokal)."""
    if not tebar_client.is_configured():
        return
    rule = database.get_rule(rule_id, tenant_id)
    if not rule:
        return
    automation_id = rule.get("tebar_automation_id")
    if not automation_id:
        return
    try:
        tebar_client.TebarClient().delete_automation(automation_id)
        _log(f"automation Tebar {automation_id} terhapus (rule {rule_id})")
    except Exception as e:
        _log(f"gagal menghapus automation {automation_id}: {e}")


# ---------------------------------------------------------------------------
# Webhook Tebar
# ---------------------------------------------------------------------------

def _resolve_tenant(event: dict, data: dict):
    """Cari (tenant_id, rule) dari event webhook: utamakan automation_id,
    fallback ke tautan akun/profile Tebar."""
    automation_id = data.get("automation_id")
    rule = database.get_rule_by_tebar_automation(automation_id) if automation_id else None
    if rule:
        return rule["tenant_id"], rule
    link = None
    if data.get("account_id"):
        link = database.get_tebar_link_by_account(data["account_id"])
    if not link and event.get("profile_id"):
        link = database.get_tebar_link_by_profile(event["profile_id"])
    if link:
        return link["tenant_id"], None
    return None, None


def _handle_automation_run(event: dict, data: dict) -> dict:
    """automation.run: DM terkirim (status 'sent') -> catat log + potong saldo."""
    result = {"event": "automation.run", "run_status": data.get("status")}
    if data.get("status") != "sent":
        return result

    tenant_id, rule = _resolve_tenant(event, data)
    if not tenant_id:
        result["billing"] = "tenant_not_found"
        _log(f"automation.run {data.get('run_id')}: tenant tidak ditemukan, saldo tidak dipotong")
        return result

    rule_id = rule["id"] if rule else None
    rule_name = rule["rule_name"] if rule else "Tebar Automation"
    recipient = str(data.get("participant_id") or "-")

    deducted = database.deduct_credit_for_dm(tenant_id, rule_name, recipient, 1)
    database.insert_dm_dispatch_log(
        tenant_id=tenant_id,
        rule_id=rule_id,
        platform="instagram",
        recipient_username=recipient,
        trigger_comment=f"tebar run {data.get('run_id') or ''} ref {data.get('trigger_ref') or ''}".strip(),
        status="SUCCESS" if deducted else "OUT_OF_CREDITS",
        credits_deducted=1 if deducted else 0,
    )
    if rule_id:
        database.increment_rule_triggered(rule_id)
    result["billing"] = "deducted" if deducted else "insufficient_credits"
    return result


def _handle_message_received(event: dict, data: dict) -> dict:
    """message.received: DM masuk dari pelanggan. Dicatat saja (sudah masuk
    tabel tebar_webhook_events); tidak ada pemotongan saldo untuk pesan masuk."""
    return {"event": "message.received", "conversation_id": data.get("conversation_id")}


def handle_webhook_event(event: dict) -> dict:
    """
    Proses satu event webhook Tebar. Idempoten: event dengan `id` yang sama
    hanya diproses sekali (pengiriman ulang dari Tebar dijawab 'duplicate').
    """
    event_id = event.get("id")
    event_type = event.get("type") or ""
    data = event.get("data") or {}

    inserted = database.record_tebar_event(event_id, event_type, event.get("profile_id"), data)
    if not inserted:
        return {"status": "duplicate"}

    if event_type == "automation.run":
        detail = _handle_automation_run(event, data)
    elif event_type == "message.received":
        detail = _handle_message_received(event, data)
    else:
        detail = {"event": event_type}
    return {"status": "processed", **detail}
