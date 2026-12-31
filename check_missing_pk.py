import json
from collections import Counter

with open("datadump.json", "r", encoding="utf-16") as f:
    data = json.load(f)

missing = [item for item in data if "pk" not in item]

print("Total records:", len(data))
print("Records without pk:", len(missing))

for item in missing:
    print("\nModel:", item.get("model"))
    print("Available keys:", list(item.keys()))
    print("Fields:", item.get("fields"))

print("\n========== RECORDS WITH PK ==========")

counts = Counter()

for item in data:
    if "pk" in item:
        counts[item["model"]] += 1

for model, count in sorted(counts.items()):
    print(f"{model}: {count}")
