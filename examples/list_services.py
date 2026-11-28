"""List all available services. Safe to run — makes no paid changes."""
import sys
sys.path.insert(0, "..")
from client import BulkFollowsClient

client = BulkFollowsClient()
services = client.services()

print(f"Total services: {len(services)}")
print()

# Group by category for easier browsing
by_category: dict[str, list[dict]] = {}
for s in services:
    by_category.setdefault(s["category"], []).append(s)

for category, items in sorted(by_category.items()):
    print(f"=== {category} ({len(items)} services) ===")
    for s in items[:5]:  # show first 5 per category
        refill = "refill ✓" if s["refill"] else "no refill"
        cancel = "cancel ✓" if s["cancel"] else "no cancel"
        print(
            f"  [{s['service']}] {s['name']}"
            f" — {s['rate']}/1K | min {s['min']} max {s['max']} | {refill} | {cancel}"
        )
    if len(items) > 5:
        print(f"  ... and {len(items) - 5} more")
    print()
