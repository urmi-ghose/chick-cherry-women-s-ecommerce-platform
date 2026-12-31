import json

with open("neon_restore.json", "r", encoding="utf-8") as f:
    data = json.load(f)

safe_data = [
    obj for obj in data
    if obj["model"] != "store.footersettings"
    and not (
        obj["model"] == "store.variationcategory"
        and obj.get("pk") in [1, 2]
    )
]

with open("neon_restore_safe.json", "w", encoding="utf-8") as f:
    json.dump(safe_data, f, ensure_ascii=False, indent=2)

print("Original records:", len(data))
print("Safe records:", len(safe_data))
print("Excluded:", len(data) - len(safe_data))
