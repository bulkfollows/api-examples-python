"""
Place a single order. Edit SERVICE_ID, LINK, QUANTITY before running.

⚠️ This creates a PAID order on your account. Confirm with:
    python add_order.py --confirm

Without --confirm, it does a dry-run that prints what would be sent
but doesn't call the API.
"""
import sys
sys.path.insert(0, "..")
from client import BulkFollowsClient

# ---- Edit these ----
SERVICE_ID = 1
LINK = "https://x.com/example"
QUANTITY = 100
# --------------------

def main():
    confirmed = "--confirm" in sys.argv

    print(f"Service ID: {SERVICE_ID}")
    print(f"Link:       {LINK}")
    print(f"Quantity:   {QUANTITY}")
    print()

    if not confirmed:
        print("DRY RUN — re-run with --confirm to actually place the order.")
        return

    client = BulkFollowsClient()

    # Optional: fetch service info first to show price & confirm it exists
    services = client.services()
    svc = next((s for s in services if s["service"] == SERVICE_ID), None)
    if not svc:
        print(f"ERROR: Service {SERVICE_ID} not found.")
        return
    print(f"Ordering: {svc['name']} at {svc['rate']}/1K")

    result = client.add_order(service=SERVICE_ID, link=LINK, quantity=QUANTITY)
    print(f"Order placed. Order ID: {result['order']}")


if __name__ == "__main__":
    main()
