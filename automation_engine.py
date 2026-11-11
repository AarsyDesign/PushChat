import os
import sqlite3
import requests
import random
import logging
from typing import Optional, Dict, Any
from database import PUSHCHAT_DB_PATH, list_rules

logger = logging.getLogger("pushdm_engine")

META_GRAPH_URL = "https://graph.facebook.com/v21.0"

def get_account_token(account_username: Optional[str] = None) -> Optional[Dict[str, str]]:
    """Ambil access token dan IG ID untuk akun Instagram yang terhubung."""
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    c = conn.cursor()
    if account_username:
        row = c.execute(
            "SELECT access_token, account_id, account_username FROM ig_connected_accounts WHERE account_username = ? AND status = 'ACTIVE'",
            (account_username,)
        ).fetchone()
    else:
        row = c.execute(
            "SELECT access_token, account_id, account_username FROM ig_connected_accounts WHERE status = 'ACTIVE' LIMIT 1"
        ).fetchone()
    conn.close()
    
    if not row:
        return None
    return {
        "access_token": row[0],
        "account_id": row[1],
        "account_username": row[2]
    }

def reply_public_comment(comment_id: str, message: str, access_token: str) -> bool:
    """Kirim balasan publik ke komentar user."""
    try:
        url = f"{META_GRAPH_URL}/{comment_id}/replies"
        resp = requests.post(
            url,
            json={"message": message},
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=10
        )
        if resp.status_code == 200:
            logger.info(f"Successfully replied public comment {comment_id}: {resp.json().get('id')}")
            return True
        else:
            logger.error(f"Failed to reply public comment {comment_id}: {resp.status_code} - {resp.text}")
            return False
    except Exception as e:
        logger.error(f"Error replying public comment: {e}")
        return False

def send_private_dm_reply(comment_id: str, recipient_id: Optional[str], text_message: str, button_label: str, button_url: str, access_token: str) -> bool:
    """
    Kirim DM balasan langsung kepada user yang berkomentar menggunakan Private Reply Meta Graph API.
    Meta mendukung Private Replies ke comment_id secara instan:
    POST /{ig-user-id}/messages dengan payload:
    {"recipient": {"comment_id": comment_id}, "message": ...}
    atau standard recipient id jika ada.
    """
    try:
        acc = get_account_token()
        if not acc:
            logger.error("No active Instagram account found in database")
            return False
        
        ig_user_id = acc["account_id"]
        url = f"{META_GRAPH_URL}/{ig_user_id}/messages"

        # Jika ada button URL dan button label, coba kirim Generic Template Card resmi (Card dengan Tombol Klik Nyata)
        if button_url:
            label = button_label if button_label else "Buka Link"
            template_payload = {
                "recipient": {"comment_id": comment_id},
                "message": {
                    "attachment": {
                        "type": "template",
                        "payload": {
                            "template_type": "generic",
                            "elements": [{
                                "title": text_message[:80],
                                "subtitle": f"Ketuk tombol di bawah untuk membuka {label}",
                                "buttons": [{
                                    "type": "web_url",
                                    "url": button_url,
                                    "title": label[:20]
                                }]
                            }]
                        }
                    }
                }
            }
            resp_tmpl = requests.post(
                url,
                json=template_payload,
                headers={"Authorization": f"Bearer {access_token}"},
                timeout=10
            )
            if resp_tmpl.status_code == 200:
                logger.info(f"Interactive Button Card DM dispatched successfully via comment_id {comment_id}: {resp_tmpl.json()}")
                return True
            else:
                logger.warning(f"Template card dispatch failed ({resp_tmpl.status_code} - {resp_tmpl.text}), falling back to standard text payload...")

        # Fallback format pesan teks bersih dengan link
        full_text = text_message
        if button_url:
            label = button_label if button_label else "Akses Link"
            full_text += f"\n\n👉 {label}:\n{button_url}"

        # 1. Coba kirim via recipient comment_id (Private Reply to comment - resmi Meta)
        payload = {
            "recipient": {"comment_id": comment_id},
            "message": {"text": full_text}
        }
        resp = requests.post(
            url,
            json=payload,
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=10
        )
        if resp.status_code == 200:
            logger.info(f"Private DM dispatched successfully via comment_id {comment_id}: {resp.json()}")
            return True

        # 2. Jika recipient_id (IGSID) tersedia, fallback ke recipient.id
        if recipient_id:
            payload2 = {
                "recipient": {"id": recipient_id},
                "message": {"text": full_text}
            }
            resp2 = requests.post(
                url,
                json=payload2,
                headers={"Authorization": f"Bearer {access_token}"},
                timeout=10
            )
            if resp2.status_code == 200:
                logger.info(f"Private DM dispatched successfully via user id {recipient_id}: {resp2.json()}")
                return True

        logger.error(f"Failed to dispatch private DM: {resp.status_code} - {resp.text}")
        return False
    except Exception as e:
        logger.error(f"Error sending private DM: {e}")
        return False

def process_comment_event(event_data: Dict[str, Any]):
    """
    Memproses event webhook komentar dari Instagram:
    1. Ekstrak data komentar (text, comment_id, from user).
    2. Cek apakah ada rule yang cocok dengan kata kunci.
    3. Eksekusi balasan publik acak & kirim Private Reply DM.
    """
    try:
        comment_id = event_data.get("id")
        text = (event_data.get("text") or "").strip().lower()
        from_user = event_data.get("from", {})
        from_username = from_user.get("username", "")
        from_id = from_user.get("id")

        if not comment_id or not text:
            return

        acc = get_account_token()
        if not acc:
            logger.warning("No active account token to process event")
            return

        bot_username = acc["account_username"].lower()
        # Hindari loop jika bot mengomentari sendiri
        if from_username and from_username.lower() == bot_username:
            logger.info("Ignoring comment from bot itself")
            return

        # Ambil daftar rules aktif dari database
        rules = list_rules("tnt_demo")
        matched_rule = None

        for rule in rules:
            if not rule.get("is_active"):
                continue
            keywords_raw = rule.get("trigger_keywords", "")
            keywords = [k.strip().lower() for k in keywords_raw.split(",") if k.strip()]
            
            # Cek apakah ada kata kunci yang cocok di dalam komentar
            for kw in keywords:
                if kw in text:
                    matched_rule = rule
                    break
            if matched_rule:
                break

        if not matched_rule:
            logger.info(f"No rule matched for comment text: '{text}'")
            return

        logger.info(f"Matched rule: '{matched_rule['rule_name']}' for comment: '{text}' by @{from_username}")
        token = acc["access_token"]

        # 1. Kirim balasan komentar publik jika dikonfigurasi
        public_reply_raw = matched_rule.get("reply_public_comment") or ""
        if public_reply_raw.strip():
            # Jika ada variasi dipisahkan tanda pipa |
            variations = [v.strip() for v in public_reply_raw.split("|") if v.strip()]
            reply_text = random.choice(variations) if variations else public_reply_raw
            reply_public_comment(comment_id, reply_text, token)

        # 2. Kirim balasan Private DM
        dm_text = matched_rule.get("reply_dm_text") or "Halo! Ini link yang kamu minta:"
        # Replace username tag jika ada
        if from_username:
            dm_text = dm_text.replace("{{username}}", f"@{from_username}")

        btn_label = matched_rule.get("button_label") or ""
        btn_url = matched_rule.get("button_url") or ""

        dm_success = send_private_dm_reply(
            comment_id=comment_id,
            recipient_id=from_id,
            text_message=dm_text,
            button_label=btn_label,
            button_url=btn_url,
            access_token=token
        )

        # Update counter triggered di database
        if dm_success:
            conn = sqlite3.connect(PUSHCHAT_DB_PATH)
            conn.execute(
                "UPDATE auto_dm_rules SET total_triggered = total_triggered + 1 WHERE id = ?",
                (matched_rule["id"],)
            )
            conn.commit()
            conn.close()

    except Exception as e:
        logger.error(f"Error processing comment event: {e}")
