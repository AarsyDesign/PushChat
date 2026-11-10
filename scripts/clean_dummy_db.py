import sqlite3

db_path = '/opt/data/work/pushchat/pushdm.db'
conn = sqlite3.connect(db_path)
c = conn.cursor()

# 1. Hapus rules dummy
c.execute("DELETE FROM auto_dm_rules WHERE id LIKE 'demo_%' OR rule_name LIKE '%Recipe%' OR rule_name LIKE '%Discount%'")

# 2. Kosongkan log pengiriman lama
c.execute("DELETE FROM dm_dispatch_logs")

# 3. Pastikan akun IG murojaahdaily.official tetap utuh
remaining_accounts = c.execute("SELECT account_username, status FROM ig_connected_accounts").fetchall()
remaining_rules = c.execute("SELECT COUNT(*) FROM auto_dm_rules").fetchone()[0]
remaining_logs = c.execute("SELECT COUNT(*) FROM dm_dispatch_logs").fetchone()[0]

conn.commit()
conn.close()

print(f"DATABASE CLEANED:")
print(f"  Connected IG accounts: {remaining_accounts}")
print(f"  Active Rules count: {remaining_rules}")
print(f"  Dispatch Logs count: {remaining_logs}")
