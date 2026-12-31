import json
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ecommerce.settings")
django.setup()

from django.apps import apps

with open("datadump.json", encoding="utf-16") as f:
    fixture = json.load(f)

targets = {
    "carts.otp": [1],
    "store.footersettings": [1],
    "store.variationcategory": [1, 2],
}

sensitive = ("password", "token", "secret", "code", "otp")

for model_name, ids in targets.items():
    model = apps.get_model(model_name)

    print("\n==========", model_name, "==========")

    for pk in ids:
        source = next(
            (x for x in fixture
             if x["model"] == model_name and x.get("pk") == pk),
            None
        )

        existing = model._base_manager.filter(pk=pk).first()

        print("\nPRIMARY KEY:", pk)

        print("SQLITE FIXTURE:")
        if source:
            fields = {
                k: v for k, v in source["fields"].items()
                if not any(s in k.lower() for s in sensitive)
            }
            print(fields)
        else:
            print("Not found")

        print("EXISTING NEON:")
        if existing:
            fields = {}
            for field in model._meta.concrete_fields:
                if field.primary_key:
                    continue
                if any(s in field.name.lower() for s in sensitive):
                    continue
                value = getattr(existing, field.attname)
                fields[field.name] = str(value)[:100]
            print(fields)
        else:
            print("Not found")
