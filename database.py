import os
import sqlite3
import uuid
from datetime import datetime, timezone

PUSHNOTIF_DB_PATH = os.getenv("PUSHNOTIF_DB_PATH", "/opt/data/work/pushnotif/pushnotif.db")
PUSHCHAT_DB_PATH = os.getenv("PUSHCHAT_DB_PATH", "/opt/data/work/pushchat/pushdm.db")

def init_pushdm_db():
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    cursor = conn.cursor()
    
    # 1. Tabel akun media sosial yang terhubung
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ig_connected_accounts (
        id TEXT PRIMARY KEY,
        tenant_id TEXT NOT NULL,
        platform TEXT NOT NULL, -- 'instagram', 'threads'
        account_username TEXT NOT NULL,
        account_id TEXT NOT NULL,
        access_token TEXT NOT NULL,
        status TEXT DEFAULT 'ACTIVE',
        created_at TEXT NOT NULL
    )
    """)

    # 2. Tabel aturan trigger Comment-to-DM
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS auto_dm_rules (
        id TEXT PRIMARY KEY,
        tenant_id TEXT NOT NULL,
        rule_name TEXT NOT NULL,
        trigger_keywords TEXT NOT NULL, -- format comma-separated: 'mau, link, harga'
        reply_public_comment TEXT, -- balasan publik: 'Cek DM ya kak!'
        reply_dm_text TEXT NOT NULL, -- isi pesan DM privat
        button_label TEXT, -- e.g. 'Beli Sekarang'
        button_url TEXT, -- e.g. 'https://tokoku.com/promo'
        require_follow INTEGER DEFAULT 0, -- Follow-Gate: 1 jika wajib follow
        is_active INTEGER DEFAULT 1,
        total_triggered INTEGER DEFAULT 0,
        created_at TEXT NOT NULL
    )
    """)

    # 3. Tabel log eksekusi DM
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dm_dispatch_logs (
        id TEXT PRIMARY KEY,
        tenant_id TEXT NOT NULL,
        rule_id TEXT,
        platform TEXT NOT NULL,
        recipient_username TEXT NOT NULL,
        trigger_comment TEXT,
        status TEXT NOT NULL, -- 'SUCCESS', 'FAILED', 'OUT_OF_CREDITS'
        credits_deducted INTEGER DEFAULT 1,
        created_at TEXT NOT NULL
    )
    """)

    # 4. Integrasi Tebar (lapisan eksekusi DM) — migrasi aman, idempoten.
    # Kolom penghubung rule -> automation Tebar.
    rule_cols = [r[1] for r in cursor.execute("PRAGMA table_info(auto_dm_rules)").fetchall()]
    if "tebar_automation_id" not in rule_cols:
        cursor.execute("ALTER TABLE auto_dm_rules ADD COLUMN tebar_automation_id TEXT")
    if "tebar_sync_error" not in rule_cols:
        cursor.execute("ALTER TABLE auto_dm_rules ADD COLUMN tebar_sync_error TEXT")

    # Tautan tenant PushChat -> profile + akun Tebar.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tebar_account_links (
        tenant_id TEXT PRIMARY KEY,
        tebar_profile_id TEXT,
        tebar_account_id TEXT NOT NULL,
        account_username TEXT,
        created_at TEXT NOT NULL
    )
    """)

    # Log event webhook Tebar; event_id unik untuk idempotensi.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tebar_webhook_events (
        event_id TEXT PRIMARY KEY,
        event_type TEXT NOT NULL,
        profile_id TEXT,
        account_id TEXT,
        automation_id TEXT,
        run_id TEXT,
        status TEXT,
        payload_json TEXT,
        received_at TEXT NOT NULL
    )
    """)

    # 5. Log event webhook Doit.id (gateway pembayaran) — mode LOG-ONLY.
    # event_id unik untuk idempotensi; signature_valid NULL berarti webhook
    # diterima tanpa verifikasi (DOIT_WEBHOOK_SECRET belum terisi).
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doit_webhook_events (
        event_id TEXT PRIMARY KEY,
        event_type TEXT NOT NULL,
        payment_id TEXT,
        reference TEXT,
        status TEXT,
        signature_valid INTEGER,
        payload_json TEXT,
        received_at TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

def list_rules(tenant_id: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM auto_dm_rules WHERE tenant_id = ? ORDER BY created_at DESC", (tenant_id,)).fetchall()
    conn.close()
    return [dict(r) for r in rows]

def create_rule(tenant_id: str, data: dict):
    rule_id = f"rule_{uuid.uuid4().hex[:10]}"
    now_str = datetime.now(timezone.utc).isoformat()
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute("""
        INSERT INTO auto_dm_rules (id, tenant_id, rule_name, trigger_keywords, reply_public_comment, reply_dm_text, button_label, button_url, require_follow, is_active, total_triggered, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 0, ?)
    """, (
        rule_id,
        tenant_id,
        data.get("rule_name", "Aturan Baru"),
        data.get("trigger_keywords", ""),
        data.get("reply_public_comment", ""),
        data.get("reply_dm_text", ""),
        data.get("button_label", ""),
        data.get("button_url", ""),
        1 if data.get("require_follow") else 0,
        now_str
    ))
    conn.commit()
    conn.close()
    return rule_id

def toggle_rule(rule_id: str, tenant_id: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    row = conn.execute("SELECT is_active FROM auto_dm_rules WHERE id = ? AND tenant_id = ?", (rule_id, tenant_id)).fetchone()
    if not row:
        conn.close()
        return None
    new_state = 0 if row[0] == 1 else 1
    conn.execute("UPDATE auto_dm_rules SET is_active = ? WHERE id = ? AND tenant_id = ?", (new_state, rule_id, tenant_id))
    conn.commit()
    conn.close()
    return new_state

def delete_rule(rule_id: str, tenant_id: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute("DELETE FROM auto_dm_rules WHERE id = ? AND tenant_id = ?", (rule_id, tenant_id))
    conn.commit()
    conn.close()
    return True

def get_tenant_balance(tenant_id: str) -> int:
    """Mengambil saldo kredit resmi dari shared database PushNotif"""
    try:
        conn = sqlite3.connect(PUSHNOTIF_DB_PATH)
        row = conn.execute("SELECT credits FROM tenants WHERE id = ?", (tenant_id,)).fetchone()
        conn.close()
        return row[0] if row else 0
    except Exception:
        return 0

def deduct_credit_for_dm(tenant_id: str, rule_name: str, recipient: str, credits_needed: int = 1) -> bool:
    """Pemotongan kredit atomik dari saldo PushNotif dengan pencatatan ledger resmi"""
    try:
        conn = sqlite3.connect(PUSHNOTIF_DB_PATH)
        cursor = conn.cursor()
        
        row = cursor.execute("SELECT credits FROM tenants WHERE id = ?", (tenant_id,)).fetchone()
        if not row or row[0] < credits_needed:
            conn.close()
            return False
            
        current_credits = row[0]
        new_balance = current_credits - credits_needed
        
        cursor.execute("UPDATE tenants SET credits = ? WHERE id = ?", (new_balance, tenant_id))
        
        ledger_id = f"tx_pc_{uuid.uuid4().hex[:10]}"
        now_str = datetime.now(timezone.utc).isoformat()
        cursor.execute("""
            INSERT INTO credit_ledger (id, tenant_id, tx_type, amount_rp, credits_delta, balance_after, description, created_at)
            VALUES (?, ?, 'USAGE', 0, ?, ?, ?, ?)
        """, (
            ledger_id,
            tenant_id,
            -credits_needed,
            new_balance,
            f"Pushchat Auto-DM to @{recipient} (Rule: {rule_name})",
            now_str
        ))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error deducting credits: {e}")
        return False

# ---------------------------------------------------------------------------
# Integrasi Tebar
# ---------------------------------------------------------------------------

def get_rule(rule_id: str, tenant_id: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM auto_dm_rules WHERE id = ? AND tenant_id = ?", (rule_id, tenant_id)).fetchone()
    conn.close()
    return dict(row) if row else None

def get_rule_by_tebar_automation(tebar_automation_id: str):
    if not tebar_automation_id:
        return None
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM auto_dm_rules WHERE tebar_automation_id = ?", (tebar_automation_id,)).fetchone()
    conn.close()
    return dict(row) if row else None

def set_rule_tebar_automation(rule_id: str, tebar_automation_id, error):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute(
        "UPDATE auto_dm_rules SET tebar_automation_id = ?, tebar_sync_error = ? WHERE id = ?",
        (tebar_automation_id, error, rule_id),
    )
    conn.commit()
    conn.close()

def increment_rule_triggered(rule_id: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute("UPDATE auto_dm_rules SET total_triggered = total_triggered + 1 WHERE id = ?", (rule_id,))
    conn.commit()
    conn.close()

def upsert_tebar_link(tenant_id: str, tebar_profile_id, tebar_account_id: str, account_username=None):
    now_str = datetime.now(timezone.utc).isoformat()
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute("""
        INSERT INTO tebar_account_links (tenant_id, tebar_profile_id, tebar_account_id, account_username, created_at)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(tenant_id) DO UPDATE SET
            tebar_profile_id = excluded.tebar_profile_id,
            tebar_account_id = excluded.tebar_account_id,
            account_username = excluded.account_username
    """, (tenant_id, tebar_profile_id, tebar_account_id, account_username, now_str))
    conn.commit()
    conn.close()

def _get_tebar_link(column: str, value):
    if not value:
        return None
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    row = conn.execute(f"SELECT * FROM tebar_account_links WHERE {column} = ?", (value,)).fetchone()
    conn.close()
    return dict(row) if row else None

def get_tebar_link_by_tenant(tenant_id: str):
    return _get_tebar_link("tenant_id", tenant_id)

def get_tebar_link_by_account(tebar_account_id: str):
    return _get_tebar_link("tebar_account_id", tebar_account_id)

def get_tebar_link_by_profile(tebar_profile_id: str):
    return _get_tebar_link("tebar_profile_id", tebar_profile_id)

def record_tebar_event(event_id, event_type: str, profile_id, data: dict) -> bool:
    """Catat event webhook Tebar. Mengembalikan False bila event_id sudah
    pernah tercatat (duplikat) sehingga aman dari pengiriman ulang."""
    import json as _json
    now_str = datetime.now(timezone.utc).isoformat()
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        cur = conn.execute("""
            INSERT INTO tebar_webhook_events
                (event_id, event_type, profile_id, account_id, automation_id, run_id, status, payload_json, received_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event_id,
            event_type,
            profile_id,
            data.get("account_id"),
            data.get("automation_id"),
            data.get("run_id"),
            data.get("status"),
            _json.dumps(data),
            now_str,
        ))
        conn.commit()
        return cur.rowcount > 0
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

# ---------------------------------------------------------------------------
# Integrasi Doit.id (gateway pembayaran) — pencatatan webhook LOG-ONLY
# ---------------------------------------------------------------------------

def record_doit_event(event_id, event_type: str, data: dict, payload_raw: str = None,
                      signature_valid=None) -> bool:
    """Catat event webhook Doit. Mengembalikan False bila event_id sudah
    pernah tercatat (duplikat) sehingga aman dari pengiriman ulang.
    `data` adalah objek payment dari payload; payload_raw (bila ada) disimpan
    apa adanya, kalau tidak, data yang diserialkan."""
    import json as _json
    now_str = datetime.now(timezone.utc).isoformat()
    sig = None if signature_valid is None else (1 if signature_valid else 0)
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        cur = conn.execute("""
            INSERT INTO doit_webhook_events
                (event_id, event_type, payment_id, reference, status, signature_valid, payload_json, received_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event_id,
            event_type,
            data.get("id"),
            data.get("reference"),
            data.get("status"),
            sig,
            payload_raw if payload_raw is not None else _json.dumps(data),
            now_str,
        ))
        conn.commit()
        return cur.rowcount > 0
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def insert_dm_dispatch_log(tenant_id: str, rule_id, platform: str, recipient_username: str,
                           trigger_comment: str, status: str, credits_deducted: int = 1):
    log_id = f"log_{uuid.uuid4().hex[:10]}"
    now_str = datetime.now(timezone.utc).isoformat()
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute("""
        INSERT INTO dm_dispatch_logs (id, tenant_id, rule_id, platform, recipient_username, trigger_comment, status, credits_deducted, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (log_id, tenant_id, rule_id, platform, recipient_username, trigger_comment, status, credits_deducted, now_str))
    conn.commit()
    conn.close()
    return log_id


def get_dispatch_stats(tenant_id: str) -> dict:
    """Statistik pengiriman DM dari dm_dispatch_logs untuk satu tenant.

    Mengembalikan total percobaan, jumlah SUCCESS, jumlah FAILED, dan
    success_rate dalam persen (None bila belum ada log sama sekali).
    """
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        row = conn.execute("""
            SELECT COUNT(*) AS total,
                   SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END) AS success,
                   SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) AS failed
            FROM dm_dispatch_logs WHERE tenant_id = ?
        """, (tenant_id,)).fetchone()
    finally:
        conn.close()
    total = row[0] or 0
    success = row[1] or 0
    failed = row[2] or 0
    success_rate = round(success * 100 / total) if total else None
    return {"total": total, "success": success, "failed": failed,
            "success_rate": success_rate}


# --- Pengguna (login Google) -------------------------------------------------
def _ensure_users_table(conn) -> None:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id TEXT PRIMARY KEY, email TEXT UNIQUE NOT NULL, name TEXT DEFAULT '', "
        "google_sub TEXT DEFAULT '', password_hash TEXT DEFAULT '', "
        "created_at TEXT DEFAULT '', last_login_at TEXT DEFAULT '')"
    )


def upsert_google_user(email: str, name: str, google_sub: str) -> dict:
    """Buat pengguna baru dari profil Google, atau perbarui nama/sub dan
    waktu login terakhir bila email sudah terdaftar. Mengembalikan baris user."""
    import time as _time
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_users_table(conn)
        now = _time.strftime("%Y-%m-%dT%H:%M:%SZ", _time.gmtime())
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if row:
            conn.execute(
                "UPDATE users SET name = ?, google_sub = ?, last_login_at = ? WHERE email = ?",
                (name or row["name"] or "", google_sub or "", now, email),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
            return dict(row)
        uid = "usr_" + os.urandom(6).hex()
        conn.execute(
            "INSERT INTO users (id, email, name, google_sub, password_hash, created_at, last_login_at) VALUES (?, ?, ?, ?, '', ?, ?)",
            (uid, email, name or "", google_sub or "", now, now),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
        return dict(row)
    finally:
        conn.close()


def get_user_by_id(user_id: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_users_table(conn)
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


# --- Login email + kata sandi -------------------------------------------------
import hashlib as _hashlib
import hmac as _hmac


def _hash_password(password: str) -> str:
    salt = os.urandom(16)
    dk = _hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 200_000)
    return f"pbkdf2_sha256$200000${salt.hex()}${dk.hex()}"


def _verify_password(password: str, stored: str) -> bool:
    try:
        algo, iters, salt_hex, hash_hex = (stored or "").split("$")
        if algo != "pbkdf2_sha256":
            return False
        dk = _hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), int(iters)
        )
        return _hmac.compare_digest(dk.hex(), hash_hex)
    except Exception:
        return False


def set_user_password(email: str, password: str, name: str = "") -> dict:
    """Buat pengguna baru dengan kata sandi, atau pasang/ganti kata sandi
    pengguna yang sudah ada (dicari berdasarkan email)."""
    import time as _time
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_users_table(conn)
        now = _time.strftime("%Y-%m-%dT%H:%M:%SZ", _time.gmtime())
        pw_hash = _hash_password(password)
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if row:
            conn.execute(
                "UPDATE users SET password_hash = ? WHERE email = ?", (pw_hash, email)
            )
            conn.commit()
            row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
            return dict(row)
        uid = "usr_" + os.urandom(6).hex()
        conn.execute(
            "INSERT INTO users (id, email, name, google_sub, password_hash, created_at, last_login_at) VALUES (?, ?, ?, '', ?, ?, '')",
            (uid, email, name or "", pw_hash, now),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
        return dict(row)
    finally:
        conn.close()


def authenticate_password_user(email: str, password: str):
    """Kembalikan dict user bila email+kata sandi cocok, else None."""
    import time as _time
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_users_table(conn)
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if not row or not row["password_hash"]:
            return None
        if not _verify_password(password, row["password_hash"]):
            return None
        now = _time.strftime("%Y-%m-%dT%H:%M:%SZ", _time.gmtime())
        conn.execute("UPDATE users SET last_login_at = ? WHERE id = ?", (now, row["id"]))
        conn.commit()
        return dict(row)
    finally:
        conn.close()


# --- Billing mandiri PushDM (Fase 2) -----------------------------------------
# Kunci kepemilikan billing adalah uid pengguna (dari sesi login). Pada bentuk
# produk saat ini satu pengguna = satu workspace, jadi dompet dan langganan
# menempel ke uid itu. Operasi dompet + aktivasi berjalan dalam satu transaksi.

BILLING_PLANS = {
    "Micron": 0,
    "Nano": 19000,
    "Mega": 49000,
    "Gigantic": 149000,
}
BILLING_PERIOD_DAYS = 30


def _ensure_billing_tables(conn) -> None:
    conn.execute("CREATE TABLE IF NOT EXISTS tenant_wallets (owner_id TEXT PRIMARY KEY, balance INTEGER NOT NULL DEFAULT 0, updated_at TEXT DEFAULT '')")
    conn.execute("CREATE TABLE IF NOT EXISTS wallet_ledger (id TEXT PRIMARY KEY, owner_id TEXT NOT NULL, kind TEXT NOT NULL, amount INTEGER NOT NULL, balance_after INTEGER NOT NULL, ref TEXT DEFAULT '', created_at TEXT DEFAULT '')")
    conn.execute("CREATE TABLE IF NOT EXISTS billing_payments (id TEXT PRIMARY KEY, owner_id TEXT NOT NULL, purpose TEXT NOT NULL, plan TEXT DEFAULT '', amount INTEGER NOT NULL, method TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending', gateway_ref TEXT DEFAULT '', qr_content TEXT DEFAULT '', hosted_url TEXT DEFAULT '', total_amount INTEGER DEFAULT 0, created_at TEXT DEFAULT '', paid_at TEXT DEFAULT '')")
    conn.execute("CREATE TABLE IF NOT EXISTS tenant_subscriptions (id TEXT PRIMARY KEY, owner_id TEXT NOT NULL, plan TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'active', started_at TEXT DEFAULT '', expires_at TEXT DEFAULT '', payment_id TEXT DEFAULT '', created_at TEXT DEFAULT '')")
    cols = [r[1] for r in conn.execute("PRAGMA table_info(billing_payments)").fetchall()]
    if "reference" not in cols:
        conn.execute("ALTER TABLE billing_payments ADD COLUMN reference TEXT DEFAULT ''")


def _billing_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _wallet_apply(conn, owner_id, delta, kind, ref):
    row = conn.execute("SELECT balance FROM tenant_wallets WHERE owner_id = ?", (owner_id,)).fetchone()
    bal = row[0] if row else 0
    new_bal = bal + delta
    if new_bal < 0:
        raise ValueError("insufficient_balance")
    now = _billing_now()
    if row:
        conn.execute("UPDATE tenant_wallets SET balance = ?, updated_at = ? WHERE owner_id = ?", (new_bal, now, owner_id))
    else:
        conn.execute("INSERT INTO tenant_wallets (owner_id, balance, updated_at) VALUES (?, ?, ?)", (owner_id, new_bal, now))
    conn.execute(
        "INSERT INTO wallet_ledger (id, owner_id, kind, amount, balance_after, ref, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
        ("led_" + uuid.uuid4().hex[:16], owner_id, kind, delta, new_bal, ref or "", now),
    )
    return new_bal


def get_wallet_balance(owner_id: str) -> int:
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        _ensure_billing_tables(conn)
        row = conn.execute("SELECT balance FROM tenant_wallets WHERE owner_id = ?", (owner_id,)).fetchone()
        return int(row[0]) if row else 0
    finally:
        conn.close()


def _customer_reference(purpose: str, plan: str = "") -> str:
    """Referensi ramah pelanggan untuk tampil di gateway & bukti bayar,
    mis. PUSHDM-TOPUP-K7QX2M9P atau PUSHDM-SUB-NANO-K7QX2M9P."""
    import secrets as _secrets
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    code = "".join(_secrets.choice(alphabet) for _ in range(8))
    if purpose == "subscription" and plan:
        return f"PUSHDM-SUB-{plan.upper()}-{code}"
    return f"PUSHDM-TOPUP-{code}"


def create_billing_payment(owner_id, purpose, plan, amount, method) -> dict:
    pid = "inv_" + uuid.uuid4().hex[:16]
    ref = _customer_reference(purpose, plan or "")
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        _ensure_billing_tables(conn)
        conn.execute(
            "INSERT INTO billing_payments (id, owner_id, purpose, plan, amount, method, status, created_at, reference) VALUES (?, ?, ?, ?, ?, ?, 'pending', ?, ?)",
            (pid, owner_id, purpose, plan or "", int(amount), method, _billing_now(), ref),
        )
        conn.commit()
    finally:
        conn.close()
    return get_billing_payment(pid)


def get_billing_payment(payment_id: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_billing_tables(conn)
        row = conn.execute("SELECT * FROM billing_payments WHERE id = ?", (payment_id,)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def attach_gateway_payment(payment_id, gateway_ref, qr_content, hosted_url, total_amount):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        _ensure_billing_tables(conn)
        conn.execute(
            "UPDATE billing_payments SET gateway_ref = ?, qr_content = ?, hosted_url = ?, total_amount = ? WHERE id = ?",
            (gateway_ref or "", qr_content or "", hosted_url or "", int(total_amount or 0), payment_id),
        )
        conn.commit()
    finally:
        conn.close()


def set_billing_payment_status(payment_id, status):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        _ensure_billing_tables(conn)
        conn.execute("UPDATE billing_payments SET status = ? WHERE id = ?", (status, payment_id))
        conn.commit()
    finally:
        conn.close()


def find_payment_for_webhook(reference: str = "", gateway_ref: str = ""):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_billing_tables(conn)
        row = None
        if reference:
            row = conn.execute("SELECT * FROM billing_payments WHERE reference = ?", (reference,)).fetchone()
            if row is None:
                row = conn.execute("SELECT * FROM billing_payments WHERE id = ?", (reference,)).fetchone()
        if row is None and gateway_ref:
            row = conn.execute("SELECT * FROM billing_payments WHERE gateway_ref = ?", (gateway_ref,)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def _activate_subscription(conn, owner_id, plan, payment_id):
    from datetime import timedelta
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    now_dt = datetime.now(timezone.utc)
    row = conn.execute(
        "SELECT expires_at FROM tenant_subscriptions WHERE owner_id = ? AND status = 'active' ORDER BY expires_at DESC LIMIT 1",
        (owner_id,),
    ).fetchone()
    base = now_dt
    if row and row[0]:
        try:
            cur = datetime.strptime(row[0], fmt).replace(tzinfo=timezone.utc)
            if cur > base:
                base = cur
        except Exception:
            pass
    expires = base + timedelta(days=BILLING_PERIOD_DAYS)
    conn.execute(
        "INSERT INTO tenant_subscriptions (id, owner_id, plan, status, started_at, expires_at, payment_id, created_at) VALUES (?, ?, ?, 'active', ?, ?, ?, ?)",
        ("sub_" + uuid.uuid4().hex[:16], owner_id, plan, now_dt.strftime(fmt), expires.strftime(fmt), payment_id or "", now_dt.strftime(fmt)),
    )
    return expires.strftime(fmt)


def mark_payment_paid(payment_id: str) -> bool:
    """Tandai pembayaran lunas dan terapkan efeknya SEKALI (idempoten).
    topup -> kredit dompet; subscription -> aktifkan/perpanjang paket 30 hari.
    True bila efek diterapkan, False bila pembayaran tidak ada / sudah lunas."""
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        _ensure_billing_tables(conn)
        row = conn.execute("SELECT owner_id, purpose, plan, amount, status FROM billing_payments WHERE id = ?", (payment_id,)).fetchone()
        if row is None:
            return False
        owner_id, purpose, plan, amount, status = row
        if status == "paid":
            return False
        conn.execute("UPDATE billing_payments SET status = 'paid', paid_at = ? WHERE id = ?", (_billing_now(), payment_id))
        if purpose == "topup":
            _wallet_apply(conn, owner_id, int(amount), "topup", payment_id)
        elif purpose == "subscription":
            _activate_subscription(conn, owner_id, plan, payment_id)
        conn.commit()
        return True
    finally:
        conn.close()


def pay_subscription_with_wallet(owner_id: str, plan: str) -> dict:
    price = BILLING_PLANS.get(plan)
    if price is None or price <= 0:
        raise ValueError("invalid_plan")
    payment = create_billing_payment(owner_id, "subscription", plan, price, "wallet")
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    try:
        _ensure_billing_tables(conn)
        _wallet_apply(conn, owner_id, -price, "subscription_payment", payment["id"])
        conn.execute("UPDATE billing_payments SET status = 'paid', paid_at = ? WHERE id = ?", (_billing_now(), payment["id"]))
        expires = _activate_subscription(conn, owner_id, plan, payment["id"])
        conn.commit()
    except Exception:
        conn.rollback()
        set_billing_payment_status(payment["id"], "failed")
        raise
    finally:
        conn.close()
    return {"payment_id": payment["id"], "plan": plan, "expires_at": expires, "wallet_balance": get_wallet_balance(owner_id)}


def get_billing_state(owner_id: str) -> dict:
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_billing_tables(conn)
        w = conn.execute("SELECT balance FROM tenant_wallets WHERE owner_id = ?", (owner_id,)).fetchone()
        sub = conn.execute(
            "SELECT plan, expires_at FROM tenant_subscriptions WHERE owner_id = ? AND status = 'active' AND expires_at > ? ORDER BY expires_at DESC LIMIT 1",
            (owner_id, _billing_now()),
        ).fetchone()
        return {
            "plan": sub["plan"] if sub else "Micron",
            "plan_expires_at": sub["expires_at"] if sub else "",
            "wallet_balance": int(w["balance"]) if w else 0,
        }
    finally:
        conn.close()


def list_billing_payments(owner_id: str, limit: int = 50) -> list:
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        _ensure_billing_tables(conn)
        rows = conn.execute(
            "SELECT * FROM billing_payments WHERE owner_id = ? ORDER BY created_at DESC, rowid DESC LIMIT ?",
            (owner_id, int(limit)),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()
