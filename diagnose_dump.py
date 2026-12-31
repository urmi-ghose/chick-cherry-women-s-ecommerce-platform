import json

with open("datadump.json", "rb") as f:
    raw = f.read()

print("First bytes:", raw[:8])

for encoding in ["utf-16", "utf-8-sig", "utf-8"]:
    try:
        data = json.loads(raw.decode(encoding))
        print("Successfully decoded using:", encoding)
        print("Total records:", len(data))
        print("Models:", sorted(set(item["model"] for item in data)))
        break
    except (UnicodeDecodeError, json.JSONDecodeError):
        continue
else:
    print("Could not decode this file using the tested encodings.")
