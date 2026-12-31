import inspect
from accounts.models import Account

print("========== ACCOUNT NATURAL KEY ==========")
print(inspect.getsource(Account.natural_key))

print("\n========== MANAGER LOOKUP ==========")
print(inspect.getsource(Account.objects.get_by_natural_key))
