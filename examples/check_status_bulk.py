"""Check up to 100 order statuses in one API call."""
import sys
sys.path.insert(0, "..")
from client import BulkFollowsClient

if len(sys.argv) < 2:
    print("Usage: python check_status_bulk.py <order_id1> <order_id2> ...")
    sys.exit(1)

order_ids = [int(x) for x in sys.argv[1:]]
client = BulkFollowsClient()
results = client.status_bulk(order_ids)

for order_id, info in results.items():
    if isinstance(info, dict) and "error" in info:
        print(f"Order {order_id}: ERROR — {info['error']}")
    else:
        print(f"Order {order_id}: {info['status']} ({info.get('remains', '0')} remaining)")
