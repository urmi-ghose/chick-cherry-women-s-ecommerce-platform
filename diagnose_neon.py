import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ecommerce.settings")
django.setup()

from django.db import connection

print("\n========== NEON DATABASE ==========")
print("Database:", connection.settings_dict["NAME"])
print("Engine:", connection.settings_dict["ENGINE"])

tables = connection.introspection.table_names()

with connection.cursor() as cursor:
    for table in sorted(tables):
        cursor.execute(
            f"SELECT COUNT(*) FROM {connection.ops.quote_name(table)}"
        )
        count = cursor.fetchone()[0]
        print(f"{table}: {count} rows")
