"""
Test webhook Doit.id (mode log-only):
- verifikasi signature PayBridge-Signature (HMAC-SHA256 "<t>.<body>")
- route POST /api/v1/doit/webhook tanpa secret: event tercatat, duplikat
  tidak dobel
- route dengan secret terisi: signature salah -> 401, benar -> 200 tercatat

Skema payload & signature mengikuti https://doit.id/docs/ ("Menerima
webhook" / "Verifikasi signature"). Tidak ada panggilan jaringan nyata.
"""
import hashlib
import hmac
import json
import sqlite3
import time

import pytest
from fastapi.testclient import TestClient

import database
import doit_client
from main import app

SECRET = "whsec_doit_test_contoh"


@pytest.fixture()
def temp_db(monkeypatch, tmp_path):
    pushchat_db = str(tmp_path / "pushdm.db")
    monkeypatch.setattr(database, "PUSHCHAT_DB_PATH", pushchat_db)
    database.init_pushdm_db()
    return pushchat_db


def _sample_event(event_id="evt_test_001"):
    return {
        "id": event_id,
        "type": "payment.paid",
        "created_at": "2026-11-30T15:00:00.000Z",
        "data": {
            "id": "pay_test_001",
            "status": "paid",
            "amount": 39000,
            "rail": "qris",
            "reference": "SUB-TNT-TEST-PRO",
            "paid_at": "2026-11-30T15:00:05.000Z",
            "metadata": {"tenant_id": "tnt_test"},
        },
    }


def _sign(body: bytes, secret: str, ts: int) -> str:
    mac = hmac.new(secret.encode(), str(ts).encode() + b"." + body, hashlib.sha256)
    return f"t={ts},v1={mac.hexdigest()}"


def _count_events(db_path):
    conn = sqlite3.connect(db_path)
    n = conn.execute("SELECT COUNT(*) FROM doit_webhook_events").fetchone()[0]
    conn.close()
    return n


# ---------------------------------------------------------------------------
# Verifikasi signature
# ---------------------------------------------------------------------------

def test_doit_verify_signature_valid_and_tampered():
    body = json.dumps(_sample_event()).encode()
    header = _sign(body, SECRET, int(time.time()))
    assert doit_client.verify_webhook_signature(body, header, SECRET) is True
    assert doit_client.verify_webhook_signature(body + b" ", header, SECRET) is False
    assert doit_client.verify_webhook_signature(body, header, "whsec_lain") is False
    assert doit_client.verify_webhook_signature(body, "", SECRET) is False
    assert doit_client.verify_webhook_signature(body, "v1=abc", SECRET) is False


# ---------------------------------------------------------------------------
# Route — tanpa secret (mode log-only): terima & catat
# ---------------------------------------------------------------------------

def test_doit_webhook_route_records_and_dedupes(temp_db, monkeypatch):
    monkeypatch.delenv("DOIT_WEBHOOK_SECRET", raising=False)
    client = TestClient(app)
    body = json.dumps(_sample_event()).encode()

    r = client.post("/api/v1/doit/webhook", content=body)
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert _count_events(temp_db) == 1

    conn = sqlite3.connect(temp_db)
    conn.row_factory = sqlite3.Row
    row = dict(conn.execute("SELECT * FROM doit_webhook_events").fetchone())
    conn.close()
    assert row["event_id"] == "evt_test_001"
    assert row["event_type"] == "payment.paid"
    assert row["payment_id"] == "pay_test_001"
    assert row["reference"] == "SUB-TNT-TEST-PRO"
    assert row["status"] == "paid"
    assert row["signature_valid"] is None  # tidak diverifikasi (secret kosong)
    assert json.loads(row["payload_json"])["id"] == "evt_test_001"

    # Pengiriman ulang event yang sama: tetap 200, tidak tercatat dobel
    r2 = client.post("/api/v1/doit/webhook", content=body)
    assert r2.status_code == 200
    assert r2.json().get("duplicate") is True
    assert _count_events(temp_db) == 1


def test_doit_webhook_route_rejects_invalid_json(temp_db, monkeypatch):
    monkeypatch.delenv("DOIT_WEBHOOK_SECRET", raising=False)
    client = TestClient(app)
    r = client.post("/api/v1/doit/webhook", content=b"bukan json")
    assert r.status_code == 400
    assert _count_events(temp_db) == 0


# ---------------------------------------------------------------------------
# Route — secret terisi: signature ditegakkan
# ---------------------------------------------------------------------------

def test_doit_webhook_route_with_secret(temp_db, monkeypatch):
    monkeypatch.setenv("DOIT_WEBHOOK_SECRET", SECRET)
    client = TestClient(app)
    body = json.dumps(_sample_event("evt_test_002")).encode()

    # Tanpa signature -> 401, tidak tercatat
    r = client.post("/api/v1/doit/webhook", content=body)
    assert r.status_code == 401
    assert _count_events(temp_db) == 0

    # Signature salah -> 401
    r = client.post(
        "/api/v1/doit/webhook", content=body,
        headers={"PayBridge-Signature": "t=1,v1=bad"},
    )
    assert r.status_code == 401
    assert _count_events(temp_db) == 0

    # Signature benar -> 200 dan tercatat sebagai terverifikasi
    header = _sign(body, SECRET, int(time.time()))
    r = client.post(
        "/api/v1/doit/webhook", content=body,
        headers={"PayBridge-Signature": header},
    )
    assert r.status_code == 200
    assert _count_events(temp_db) == 1
    conn = sqlite3.connect(temp_db)
    sig = conn.execute(
        "SELECT signature_valid FROM doit_webhook_events WHERE event_id = 'evt_test_002'"
    ).fetchone()[0]
    conn.close()
    assert sig == 1
