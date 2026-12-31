import json
import os
import django
from collections import defaultdict

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ecommerce.settings")
django.setup()

from django.apps import apps

with open("datadump.json", encoding="utf-16") as f:
    fixture = json.load(f)

print("Fixture records:", len(fixture))

conflicts = defaultdict(list)
checked = defaultdict(int)

for item in fixture:
    model = apps.get_model(item["model"])

    if "pk" not in item:
        continue

    pk = item["pk"]
    checked[item["model"]] += 1

    if model._base_manager.filter(pk=pk).exists():
        conflicts[item["model"]].append(pk)

print("\n========== NEON PRIMARY KEY CHECK ==========")

for name in sorted(checked):
    found = conflicts[name]
    print(
        f"{name}: checked={checked[name]}, "
        f"conflicts={len(found)}, IDs={found[:10]}"
    )

print("\n========== SUMMARY ==========")
print("Models checked:", len(checked))
print("Total conflicting records:", sum(len(x) for x in conflicts.values()))