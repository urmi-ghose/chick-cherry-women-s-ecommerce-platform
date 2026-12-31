from django.core.management import call_command
from django.db import transaction

try:
    with transaction.atomic(using="default"):
        call_command(
            "loaddata",
            "neon_restore_safe.json",
            database="default",
            verbosity=2
        )

        raise RuntimeError("__DRY_RUN_ROLLBACK__")

except RuntimeError as exc:
    if str(exc) == "__DRY_RUN_ROLLBACK__":
        print("\nDRY RUN PASSED: All database changes were rolled back.")
    else:
        raise
