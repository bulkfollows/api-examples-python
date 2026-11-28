"""Cancel one or more orders. Only works on services where cancel=true."""
import sys
sys.path.insert(0, "..")
from client import BulkFollowsClient

if len(sys.argv) < 2:
    print("Usage: python cancel_orders.py <order_id1> <order_id2> ...")
    sys.exit(1)

order_ids = [int(x) for x in sys.argv[1:]]
client = BulkFollowsClient()
results = client.cancel(order_ids)

for item in results:
    order = item["order"]
    cancel = item["cancel"]
    if isinstance(cancel, dict) and "error" in cancel:
        print(f"Order {order}: ERROR — {cancel['error']}")
    elif cancel == 1:
        print(f"Order {order}: cancellation accepted")
    else:
        print(f"Order {order}: {cancel}")
