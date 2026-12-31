import sqlite3

db = sqlite3.connect("db.sqlite3")
tables = db.execute(
    "SELECT name FROM sqlite_master WHERE type='table' "
    "AND name NOT LIKE 'sqlite_%'"
).fetchall()

print("\n========== SQLITE DATABASE ==========")

for (table,) in tables:
    count = db.execute(
        f'SELECT COUNT(*) FROM "{table}"'
    ).fetchone()[0]
    print(f"{table}: {count} rows")

db.close()
