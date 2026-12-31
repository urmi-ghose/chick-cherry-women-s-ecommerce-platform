import json

with open("datadump.json", encoding="utf-16") as f:
    data = json.load(f)

models = [
    "accounts.userprofile",
    "carts.cart",
    "carts.order",
    "carts.otp",
    "carts.paymentaccount",
]

for model in models:
    print(f"\n========== {model} ==========")

    records = [x for x in data if x["model"] == model]

    for item in records[:5]:
        fields = item.get("fields", {})
        relationships = {
            k: v for k, v in fields.items()
            if any(word in k.lower() for word in
                   ["user", "account", "customer", "owner"])
        }
        print("PK:", item.get("pk"))
        print("Relationships:", relationships)
