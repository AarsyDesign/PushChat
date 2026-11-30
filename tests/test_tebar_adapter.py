"""
Test adapter PushChat -> Tebar:
- pemetaan rule -> payload POST /v1/automations
- client HTTP (mock transport, tanpa memanggil Tebar beneran)
- verifikasi tanda tangan webhook
- penanganan event webhook (idempoten + pemotongan saldo)
- sinkronisasi rule -> automation (client palsu)
- route POST /api/v1/tebar/webhook

Test ini tidak mengubah env/path database di level modul; setiap test yang
butuh database memakai monkeypatch ke file sementara.
"""
import hashlib
import hmac
import json
import sqlite3
import time

import httpx
import pytest
from fastapi.testclient import TestClient

import database
import tebar_client
import tebar_sync
from main import app

TENANT = "tnt_tebar_test"


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture()
def temp_dbs(monkeypatch, tmp_path):
    pushchat_db = str(tmp_path / "pushdm.db")
    pushnotif_db = str(tmp_path / "pushnotif.db")
    monkeypatch.setattr(database, "PUSHCHAT_DB_PATH", pushchat_db)
    monkeypatch.setattr(database, "PUSHNOTIF_DB_PATH", pushnotif_db)

    conn = sqlite3.connect(pushnotif_db)
    conn.execute("CREATE TABLE tenants (id TEXT PRIMARY KEY, name TEXT, email TEXT, credits INTEGER)")
    conn.execute("""
        CREATE TABLE credit_ledger (
            id TEXT PRIMARY KEY, tenant_id TEXT, tx_type TEXT, amount_rp INTEGER,
            credits_delta INTEGER, balance_after INTEGER, description TEXT, created_at TEXT
        )
    """)
    conn.execute("INSERT INTO tenants (id, name, email, credits) VALUES (?, 'Tester', 't@t.id', 10)", (TENANT,))
    conn.commit()
    conn.close()

    database.init_pushdm_db()
    return {"pushchat": pushchat_db, "pushnotif": pushnotif_db}


def _make_rule(tenant=TENANT, **overrides):
    data = {
        "rule_name": "Promo",
        "trigger_keywords": "promo, diskon",
        "reply_public_comment": "Cek DM ya kak!",
        "reply_dm_text": "Halo! Ini link promonya",
        "button_label": "Lihat Promo",
        "button_url": "https://tokoku.id/promo",
        "require_follow": False,
    }
    data.update(overrides)
    rule_id = database.create_rule(tenant, data)
    return database.get_rule(rule_id, tenant)


# ---------------------------------------------------------------------------
# Pemetaan payload
# ---------------------------------------------------------------------------

def test_build_payload_basic():
    rule = {
        "rule_name": "Promo Diskon",
        "trigger_keywords": "diskon, promo ,mau",
        "reply_public_comment": "Cek DM ya kak!",
        "reply_dm_text": "Ini kuponnya: PROMO50",
        "button_label": "Klaim",
        "button_url": "https://tokoku.id/kupon",
        "require_follow": 0,
        "is_active": 1,
    }
    payload = tebar_client.build_automation_payload(rule, "acc-uuid-1")
    assert payload["account_id"] == "acc-uuid-1"
    assert payload["kind"] == "comment_to_dm"
    assert payload["name"] == "Promo Diskon"
    assert payload["enabled"] is True
    assert payload["trigger"] == {"scope": "any", "keywords": ["diskon", "promo", "mau"], "match": "contains"}
    assert payload["actions"]["message"]["text"] == "Ini kuponnya: PROMO50"
    assert payload["actions"]["message"]["buttons"] == [
        {"type": "web_url", "title": "Klaim", "url": "https://tokoku.id/kupon"}
    ]
    assert payload["actions"]["public_replies"] == ["Cek DM ya kak!"]
    assert "follow_gate" not in payload["actions"]


def test_build_payload_follow_gate_and_any_keyword():
    rule = {
        "rule_name": "Gate",
        "trigger_keywords": "",
        "reply_public_comment": "",
        "reply_dm_text": "Link rahasia",
        "button_label": "",
        "button_url": "",
        "require_follow": 1,
        "is_active": 0,
    }
    payload = tebar_client.build_automation_payload(rule, "acc-uuid-2")
    assert payload["trigger"]["match"] == "any"
    assert payload["trigger"]["keywords"] == []
    assert payload["enabled"] is False
    assert "buttons" not in payload["actions"]["message"]
    assert "public_replies" not in payload["actions"]
    gate = payload["actions"]["follow_gate"]
    assert gate["button_title"] == "Sudah Follow"
    assert gate["ask_text"] and gate["retry_text"]


# ---------------------------------------------------------------------------
# Client HTTP (mock)
# ---------------------------------------------------------------------------

def test_client_create_automation_sends_bearer():
    captured = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["auth"] = request.headers.get("Authorization")
        captured["url"] = str(request.url)
        captured["body"] = json.loads(request.content.decode())
        return httpx.Response(200, json={"id": "auto-9", "kind": "comment_to_dm"})

    client = tebar_client.TebarClient(api_key="test-key-123", transport=httpx.MockTransport(handler))
    resp = client.create_automation({"account_id": "acc", "kind": "comment_to_dm", "name": "x", "trigger": {}, "actions": {}})
    assert resp["id"] == "auto-9"
    assert captured["auth"] == "Bearer test-key-123"
    assert captured["url"] == "https://api.tebar.app/v1/automations"
    assert captured["body"]["kind"] == "comment_to_dm"


def test_client_raises_on_http_error():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(403, json={"error": "plan_required"})

    client = tebar_client.TebarClient(api_key="test-key-123", transport=httpx.MockTransport(handler))
    with pytest.raises(tebar_client.TebarError):
        client.list_accounts()


# ---------------------------------------------------------------------------
# Tanda tangan webhook
# ---------------------------------------------------------------------------

SECRET = "whsec_test_secret"


def _sign(body: bytes, secret: str, ts: int) -> str:
    sig = hmac.new(secret.encode(), str(ts).encode() + b"." + body, hashlib.sha256).hexdigest()
    return f"t={ts},v1={sig}"


def test_verify_signature_valid_and_tampered():
    body = b'{"id":"evt_1","type":"automation.run","data":{}}'
    now = int(time.time())
    header = _sign(body, SECRET, now)
    assert tebar_client.verify_webhook_signature(body, header, SECRET, now=now) is True
    assert tebar_client.verify_webhook_signature(body + b" ", header, SECRET, now=now) is False
    assert tebar_client.verify_webhook_signature(body, header, "whsec_lain", now=now) is False
    assert tebar_client.verify_webhook_signature(body, "", SECRET, now=now) is False


def test_verify_signature_rejects_stale_timestamp():
    body = b'{"id":"evt_2"}'
    stale = int(time.time()) - 3600
    header = _sign(body, SECRET, stale)
    assert tebar_client.verify_webhook_signature(body, header, SECRET) is False


# ---------------------------------------------------------------------------
# Penanganan event webhook: billing + idempotensi
# ---------------------------------------------------------------------------

def _automation_run_event(event_id="evt_run_1", status="sent"):
    return {
        "id": event_id,
        "type": "automation.run",
        "created_at": "2026-11-30T00:00:00Z",
        "profile_id": "prof-1",
        "data": {
            "automation_id": "auto-123",
            "run_id": "run-1",
            "account_id": "acc-1",
            "status": status,
            "reason": None,
            "trigger_ref": "comment-1",
            "participant_id": "998877",
            "finished_at": "2026-11-30T00:00:01Z",
        },
    }


def test_webhook_automation_run_deducts_once(temp_dbs):
    rule = _make_rule()
    database.upsert_tebar_link(TENANT, "prof-1", "acc-1", "akunig")
    database.set_rule_tebar_automation(rule["id"], "auto-123", None)

    result = tebar_sync.handle_webhook_event(_automation_run_event())
    assert result["status"] == "processed"
    assert result["billing"] == "deducted"
    assert database.get_tenant_balance(TENANT) == 9

    # Pengiriman ulang event yang sama: tidak memotong dua kali
    result2 = tebar_sync.handle_webhook_event(_automation_run_event())
    assert result2["status"] == "duplicate"
    assert database.get_tenant_balance(TENANT) == 9

    # Run yang skipped tidak memotong saldo
    result3 = tebar_sync.handle_webhook_event(_automation_run_event("evt_run_2", status="skipped"))
    assert result3["status"] == "processed"
    assert database.get_tenant_balance(TENANT) == 9


def test_webhook_message_received_logged_without_billing(temp_dbs):
    event = {
        "id": "evt_msg_1",
        "type": "message.received",
        "profile_id": "prof-1",
        "data": {"message_id": "m1", "conversation_id": "conv-1", "account_id": "acc-1",
                 "participant_id": "555", "participant_username": "pembeli", "kind": "text",
                 "text": "halo kak", "sent_at": "2026-11-30T00:00:00Z"},
    }
    result = tebar_sync.handle_webhook_event(event)
    assert result["status"] == "processed"
    assert database.get_tenant_balance(TENANT) == 10


# ---------------------------------------------------------------------------
# Sinkronisasi rule -> automation (client palsu)
# ---------------------------------------------------------------------------

class FakeTebarClient:
    calls = []

    def __init__(self, *args, **kwargs):
        pass

    def create_automation(self, payload):
        FakeTebarClient.calls.append(("create", payload))
        return {"id": "auto-fake-1"}

    def update_automation(self, automation_id, patch):
        FakeTebarClient.calls.append(("update", automation_id, patch))
        return {"id": automation_id}

    def delete_automation(self, automation_id):
        FakeTebarClient.calls.append(("delete", automation_id))
        return {}


def test_sync_rule_lifecycle(temp_dbs, monkeypatch):
    monkeypatch.setenv("TEBAR_API_KEY", "test-key-123")
    monkeypatch.setattr(tebar_client, "TebarClient", FakeTebarClient)
    FakeTebarClient.calls = []

    rule = _make_rule()
    database.upsert_tebar_link(TENANT, "prof-1", "acc-1", "akunig")

    tebar_sync.sync_rule_created(rule["id"], TENANT)
    saved = database.get_rule(rule["id"], TENANT)
    assert saved["tebar_automation_id"] == "auto-fake-1"
    assert FakeTebarClient.calls[0][0] == "create"
    assert FakeTebarClient.calls[0][1]["kind"] == "comment_to_dm"

    tebar_sync.sync_rule_toggled(rule["id"], TENANT, 0)
    assert ("update", "auto-fake-1", {"enabled": False}) in FakeTebarClient.calls

    tebar_sync.sync_rule_deleted(rule["id"], TENANT)
    assert ("delete", "auto-fake-1") in FakeTebarClient.calls


def test_sync_noop_when_not_configured(temp_dbs, monkeypatch):
    monkeypatch.delenv("TEBAR_API_KEY", raising=False)
    rule = _make_rule()
    # Tidak boleh error dan tidak mengubah rule
    tebar_sync.sync_rule_created(rule["id"], TENANT)
    tebar_sync.sync_rule_toggled(rule["id"], TENANT, 0)
    tebar_sync.sync_rule_deleted(rule["id"], TENANT)
    saved = database.get_rule(rule["id"], TENANT)
    assert saved["tebar_automation_id"] is None


# ---------------------------------------------------------------------------
# Route webhook
# ---------------------------------------------------------------------------

def test_tebar_webhook_route(temp_dbs, monkeypatch):
    client = TestClient(app)
    body = json.dumps({
        "id": "evt_route_1",
        "type": "message.received",
        "data": {"account_id": "acc-1", "conversation_id": "conv-1", "message_id": "m1"},
    }).encode()

    # Secret belum diatur -> 503
    monkeypatch.delenv("TEBAR_WEBHOOK_SECRET", raising=False)
    r = client.post("/api/v1/tebar/webhook", content=body)
    assert r.status_code == 503

    monkeypatch.setenv("TEBAR_WEBHOOK_SECRET", SECRET)
    # Tanda tangan salah -> 401
    r = client.post("/api/v1/tebar/webhook", content=body, headers={"Tebar-Signature": "t=1,v1=bad"})
    assert r.status_code == 401

    # Tanda tangan benar -> 200 processed; kirim ulang -> duplicate
    header = _sign(body, SECRET, int(time.time()))
    r = client.post("/api/v1/tebar/webhook", content=body, headers={"Tebar-Signature": header})
    assert r.status_code == 200
    assert r.json()["status"] == "processed"

    r2 = client.post("/api/v1/tebar/webhook", content=body, headers={"Tebar-Signature": header})
    assert r2.status_code == 200
    assert r2.json()["status"] == "duplicate"
