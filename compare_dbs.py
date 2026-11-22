import sqlite3
old_db = sqlite3.connect(r"C:\Users\User\Downloads\Telegram Desktop\cheat_bot.db").cursor()
new_db = sqlite3.connect("games.db").cursor()
old_keys = set(r[0] for r in old_db.execute("SELECT cheat_key FROM files").fetchall())
new_links = set(r[0] for r in new_db.execute("SELECT deep_link FROM games WHERE deep_link != '' AND deep_link IS NOT NULL").fetchall())
only_old = old_keys - new_links
only_new = new_links - old_keys
print(f"Old keys: {len(old_keys)}, New deep_links: {len(new_links)}")
print(f"Only in old (no deep_link in new): {len(only_old)}")
for k in list(only_old)[:10]:
    print(f"  {k}")
print(f"Only in new (extra): {len(only_new)}")
for k in list(only_new)[:10]:
    print(f"  {k}")

# Check which old keys have valid file_id in old DB
old_with_fid = set(r[0] for r in old_db.execute("SELECT cheat_key FROM files WHERE file_id != '' AND file_id IS NOT NULL").fetchall())
print(f"\nOld keys with file_id: {len(old_with_fid)}")

# Check which new games have valid message_id
new_with_mid = set(r[0] for r in new_db.execute("SELECT deep_link FROM games WHERE message_id != '' AND message_id IS NOT NULL").fetchall())
print(f"New games with message_id: {len(new_with_mid)}")

overlap = old_keys & new_links
print(f"Overlap (matched): {len(overlap)}")
no_fid = overlap - new_with_mid
print(f"Matched but no message_id: {len(no_fid)}")
for k in list(no_fid)[:10]:
    print(f"  {k}")
