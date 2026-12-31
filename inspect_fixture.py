import json
from collections import Counter

with open("datadump.json", "r", encoding="utf-16") as f:
    data = json.load(f)

counts = Counter(item["model"] for item in data)

print("\n========== FIXTURE CONTENTS ==========")
print("Total records:", len(data))

for model, count in sorted(counts.items()):
    print(f"{model}: {count}")

print("\n========== PRIMARY KEY CHECK ==========")

for model in sorted(counts):
    ids = [
        item["pk"]
        for item in data
        if item["model"] == model
    ]
    print(f"{model}: min ID={min(ids)}, max ID={max(ids)}")
