import json
from collections import Counter

with open("datadump.json", encoding="utf-16") as f:
    data = json.load(f)

excluded = {
    "admin.logentry",
    "carts.otp",
    "sessions.session",
}

filtered = [
    item for item in data
    if item["model"] not in excluded
]

with open("neon_restore.json", "w", encoding="utf-8") as f:
    json.dump(filtered, f, indent=2, ensure_ascii=False)

print("========== RESTORE FIXTURE ==========")
print("Original records:", len(data))
print("Excluded records:", len(data) - len(filtered))
print("Records to restore:", len(filtered))

for model, count in sorted(
    Counter(x["model"] for x in filtered).items()
):
    print(f"{model}: {count}")

print("\nCreated neon_restore.json")
