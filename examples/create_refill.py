"""Create a refill request for an order."""
import sys
sys.path.insert(0, "..")
from client import BulkFollowsClient

if len(sys.argv) < 2:
    print("Usage: python create_refill.py <order_id>")
    sys.exit(1)

ORDER_ID = int(sys.argv[1])
client = BulkFollowsClient()

try:
    result = client.refill(ORDER_ID)
    print(f"Refill created. Refill ID: {result['refill']}")
except Exception as e:
    print(f"Refill failed: {e}")
