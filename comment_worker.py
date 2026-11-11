import time
import requests
import logging
import sqlite3
import random
from database import PUSHCHAT_DB_PATH, list_rules

logger = logging.getLogger("comment_syncer")
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

META_GRAPH_URL = "https://graph.facebook.com/v21.0"

def get_token():
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    c = conn.cursor()
    row = c.execute("SELECT access_token, account_id, account_username FROM ig_connected_accounts WHERE status = 'ACTIVE' LIMIT 1").fetchone()
    conn.close()
    if row:
        return {"token": row[0], "ig_id": row[1], "username": row[2]}
    return None

def init_processed_comments_table():
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS processed_comments (
            comment_id TEXT PRIMARY KEY,
            username TEXT,
            text TEXT,
            processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def is_processed(comment_id: str) -> bool:
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    c = conn.cursor()
    row = c.execute("SELECT comment_id FROM processed_comments WHERE comment_id = ?", (comment_id,)).fetchone()
    conn.close()
    return row is not None

def mark_processed(comment_id: str, username: str, text: str):
    conn = sqlite3.connect(PUSHCHAT_DB_PATH)
    conn.execute("INSERT OR REPLACE INTO processed_comments (comment_id, username, text) VALUES (?, ?, ?)", (comment_id, username, text))
    conn.commit()
    conn.close()

def sync_and_process():
    acc = get_token()
    if not acc:
        return
    token = acc["token"]
    ig_id = acc["ig_id"]
    bot_username = acc["username"].lower()

    # Ambil 5 media terbaru
    try:
        url_media = f"{META_GRAPH_URL}/{ig_id}/media?fields=id,caption&limit=5&access_token={token}"
        res = requests.get(url_media, timeout=10).json()
        media_list = res.get("data", [])
    except Exception as e:
        logger.error(f"Error fetching media: {e}")
        return

    # Ambil rules
    rules = list_rules("tnt_demo")
    active_rules = [r for r in rules if r.get("is_active")]

    for media in media_list:
        m_id = media["id"]
        try:
            url_comments = f"{META_GRAPH_URL}/{m_id}/comments?fields=id,text,username,timestamp&limit=25&access_token={token}"
            c_res = requests.get(url_comments, timeout=10).json()
            comments = c_res.get("data", [])
        except Exception as e:
            continue

        for cm in comments:
            cm_id = cm["id"]
            text = (cm.get("text") or "").strip().lower()
            username = (cm.get("username") or "").strip()

            if is_processed(cm_id):
                continue

            # Jangan proses jika dari bot sendiri
            if username.lower() == bot_username:
                mark_processed(cm_id, username, text)
                continue

            # Cocokkan rule
            matched = None
            for rule in active_rules:
                kws = [k.strip().lower() for k in rule.get("trigger_keywords", "").split(",") if k.strip()]
                for kw in kws:
                    if kw in text:
                        matched = rule
                        break
                if matched:
                    break

            if matched:
                logger.info(f"⚡ Processing comment {cm_id} from @{username}: '{text}' (Matched: {matched['rule_name']})")
                
                # 1. Reply comment
                pub_msg = matched.get("reply_public_comment") or "Siap, cek DM ya!"
                variations = [v.strip() for v in pub_msg.split("|") if v.strip()]
                reply_txt = random.choice(variations) if variations else pub_msg
                try:
                    requests.post(
                        f"{META_GRAPH_URL}/{cm_id}/replies",
                        json={"message": reply_txt},
                        headers={"Authorization": f"Bearer {token}"},
                        timeout=10
                    )
                except Exception as e:
                    logger.error(f"Error replying to comment {cm_id}: {e}")

                # 2. Kirim DM (Coba kirim Button Card interaktif dulu, fallback ke teks)
                dm_body = matched.get("reply_dm_text") or "Halo! Ini link materi:"
                dm_body = dm_body.replace("{{username}}", f"@{username}")
                btn_lbl = matched.get("button_label") or "Akses Link"
                btn_url = matched.get("button_url") or ""

                dm_dispatched = False
                if btn_url:
                    tmpl_payload = {
                        "recipient": {"comment_id": cm_id},
                        "message": {
                            "attachment": {
                                "type": "template",
                                "payload": {
                                    "template_type": "generic",
                                    "elements": [{
                                        "title": dm_body[:80],
                                        "subtitle": f"Klik tombol di bawah untuk membuka {btn_lbl}",
                                        "buttons": [{
                                            "type": "web_url",
                                            "url": btn_url,
                                            "title": btn_lbl[:20]
                                        }]
                                    }]
                                }
                            }
                        }
                    }
                    try:
                        tmpl_res = requests.post(
                            f"{META_GRAPH_URL}/{ig_id}/messages",
                            json=tmpl_payload,
                            headers={"Authorization": f"Bearer {token}"},
                            timeout=10
                        )
                        if tmpl_res.status_code == 200:
                            logger.info(f"✅ Interactive Card DM with Button delivered to @{username}")
                            dm_dispatched = True
                        else:
                            logger.warning(f"Template card failed ({tmpl_res.status_code}), sending text fallback...")
                    except Exception as e:
                        logger.error(f"Error sending button card: {e}")

                if not dm_dispatched:
                    text_fallback = dm_body
                    if btn_url:
                        text_fallback += f"\n\n👉 {btn_lbl}:\n{btn_url}"
                    try:
                        dm_payload = {
                            "recipient": {"comment_id": cm_id},
                            "message": {"text": text_fallback}
                        }
                        dm_res = requests.post(
                            f"{META_GRAPH_URL}/{ig_id}/messages",
                            json=dm_payload,
                            headers={"Authorization": f"Bearer {token}"},
                            timeout=10
                        )
                        if dm_res.status_code == 200:
                            logger.info(f"✅ Text DM delivered successfully to @{username}")
                    except Exception as e:
                        logger.error(f"Error sending DM: {e}")

                # Mark processed & count
                mark_processed(cm_id, username, text)
                conn = sqlite3.connect(PUSHCHAT_DB_PATH)
                conn.execute("UPDATE auto_dm_rules SET total_triggered = total_triggered + 1 WHERE id = ?", (matched["id"],))
                conn.commit()
                conn.close()
            else:
                # Mark processed agar tidak di-scan ulang
                mark_processed(cm_id, username, text)

if __name__ == "__main__":
    init_processed_comments_table()
    logger.info("Starting Comment Sync Worker (polling every 3s)...")
    while True:
        try:
            sync_and_process()
        except Exception as e:
            logger.error(f"Worker loop error: {e}")
        time.sleep(3)
