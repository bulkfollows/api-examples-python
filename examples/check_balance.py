"""Print the account balance. Safe to run — makes no paid changes."""
import sys
sys.path.insert(0, "..")
from client import BulkFollowsClient

client = BulkFollowsClient()
result = client.balance()
print(f"Balance: {result['balance']} {result['currency']}")
