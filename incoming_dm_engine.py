import requests
import logging
from typing import Optional, Dict, Any
from database import list_rules
from automation_engine import get_account_token, META_GRAPH_URL

logger = logging.getLogger("incoming_dm_engine")

def send_button_template_dm(recipient_id: str, text: str, button_label: str, button_url: str, access_token: str) -> bool:
    """
    Kirim Button Template Card resmi ke user di dalam 24-Hour Messaging Window.
    Format ini persis seperti yang digunakan @buildwithangga:
    Teks ajakan + Tombol Interaktif URL ("Klaim Now 📜").
    """
    try:
        acc = get_account_token()
        if not acc:
            return False
        
        ig_user_id = acc["account_id"]
        url = f"{META_GRAPH_URL}/{ig_user_id}/messages"

        label = button_label if button_label else "Akses Link"
        
        # Generic Template Button Card Meta API
        payload = {
            "recipient": {"id": recipient_id},
            "message": {
                "attachment": {
                    "type": "template",
                    "payload": {
                        "template_type": "generic",
                        "elements": [
                            {
                                "title": text[:80],
                                "subtitle": f"Ketuk tombol di bawah untuk membuka {label}",
                                "buttons": [
                                    {
                                        "type": "web_url",
                                        "url": button_url,
                                        "title": label[:20]
                                    }
                                ]
                            }
                        ]
                    }
                }
            }
        }

        resp = requests.post(
            url,
            json=payload,
            headers={"Authorization": f"Bearer {access_token}"},
            timeout=10
        )

        if resp.status_code == 200:
            logger.info(f"✅ Success sending Button Card to {recipient_id}: {resp.json()}")
            return True
        else:
            logger.warning(f"Failed sending Button Card ({resp.status_code} - {resp.text}), trying text fallback...")
            # Fallback ke pesan teks
            fallback_payload = {
                "recipient": {"id": recipient_id},
                "message": {"text": f"{text}\n\n👉 {label}:\n{button_url}"}
            }
            resp_fallback = requests.post(
                url,
                json=fallback_payload,
                headers={"Authorization": f"Bearer {access_token}"},
                timeout=10
            )
            return resp_fallback.status_code == 200
    except Exception as e:
        logger.error(f"Error sending button template DM: {e}")
        return False

def react_to_message(message_id: str, access_token: str, reaction: str = "love") -> bool:
    """Beri reaksi emoji (seperti emoji love ❤️ pada chat @buildwithangga)"""
    try:
        acc = get_account_token()
        if not acc:
            return False
        ig_user_id = acc["account_id"]
        url = f"{META_GRAPH_URL}/{ig_user_id}/messages"
        payload = {
            "recipient": {"message_id": message_id},
            "sender_action": "react",
            "payload": {"reaction": reaction}
        }
        resp = requests.post(url, json=payload, headers={"Authorization": f"Bearer {access_token}"}, timeout=5)
        return resp.status_code == 200
    except Exception:
        return False

def process_incoming_dm_message(messaging_event: Dict[str, Any]):
    """
    Memproses DM masuk dari user (misal balasan Story atau DM langsung 'Mauuu', 'info', dll).
    Karena user yang mengirim pesan duluan, Jendela 24 Jam Meta RESMI TERBUKA AKTIF!
    """
    try:
        sender = messaging_event.get("sender", {})
        sender_id = sender.get("id")
        message = messaging_event.get("message", {})
        text = (message.get("text") or "").strip().lower()
        mid = message.get("mid")
        is_echo = message.get("is_echo", False)

        # Abaikan pesan keluar dari akun sendiri
        if is_echo or not sender_id or not text:
            return

        acc = get_account_token()
        if not acc:
            return
        token = acc["access_token"]

        # Cek apakah cocok dengan rules
        rules = list_rules("tnt_demo")
        matched = None
        for r in rules:
            if not r.get("is_active"):
                continue
            kws = [k.strip().lower() for k in (r.get("trigger_keywords") or "").split(",") if k.strip()]
            for kw in kws:
                if kw in text:
                    matched = r
                    break
            if matched:
                break

        if matched:
            logger.info(f"⚡ Incoming DM matched rule '{matched['rule_name']}' from user {sender_id}: '{text}'")
            
            # 1. Beri reaksi emoji love jika ada mid
            if mid:
                react_to_message(mid, token, "love")

            # 2. Kirim balasan berformat Button Template Card ("Klaim Now / Access Link")
            dm_text = matched.get("reply_dm_text") or "Halo! Ini materi yang kamu minta:"
            btn_label = matched.get("button_label") or "Akses Link"
            btn_url = matched.get("button_url") or "https://murojaahdaily.com"

            send_button_template_dm(
                recipient_id=sender_id,
                text=dm_text,
                button_label=btn_label,
                button_url=btn_url,
                access_token=token
            )
    except Exception as e:
        logger.error(f"Error handling incoming DM: {e}")
