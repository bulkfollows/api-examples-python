"""Check one order's status. Safe to run — makes no paid changes."""
import sys
sys.path.insert(0, "..")
from client import BulkFollowsClient

ORDER_ID = int(sys.argv[1]) if len(sys.argv) > 1 else 0

if ORDER_ID == 0:
    print("Usage: python check_status.py <order_id>")
    sys.exit(1)

client = BulkFollowsClient()
result = client.status(ORDER_ID)
print(f"Order {ORDER_ID}:")
for k, v in result.items():
    print(f"  {k}: {v}")
