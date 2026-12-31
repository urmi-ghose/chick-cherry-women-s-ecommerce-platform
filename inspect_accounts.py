import json

with open("datadump.json", encoding="utf-16") as f:
    data = json.load(f)

print("FIXTURE ACCOUNTS:")

for item in data:
    if item["model"] == "accounts.account":
        print({
            "pk": item.get("pk", "MISSING"),
            "username": item["fields"].get("username"),
            "email": item["fields"].get("email")
        })
