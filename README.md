# BulkFollows API — Python Examples

Python client and runnable examples for the [BulkFollows API](https://bulkfollows.com/api). Full API reference: https://github.com/BulkFollows/api-docs

## Requirements

- Python 3.8+
- `requests`

Install:

```bash
pip install -r requirements.txt
```

## Setup

Set your API key as an environment variable:

```bash
export BULKFOLLOWS_API_KEY="your-api-key-here"
```

Keep the key on your server. Never commit it to a repo or expose it in client-side code.

## Usage

The `client.py` module exposes a `BulkFollowsClient` class that wraps every API action. Every example script imports from it.

```python
from client import BulkFollowsClient

client = BulkFollowsClient()  # reads BULKFOLLOWS_API_KEY from env
print(client.balance())
```

## Examples

| File | What it does |
|---|---|
| `examples/list_services.py` | Fetches the services catalogue |
| `examples/check_balance.py` | Prints the account balance |
| `examples/add_order.py` | Places a single order |
| `examples/check_status.py` | Checks one order's status |
| `examples/check_status_bulk.py` | Checks up to 100 order statuses in one call |
| `examples/create_refill.py` | Creates a refill for an order |
| `examples/cancel_orders.py` | Cancels one or more orders |

Run any example:

```bash
python examples/check_balance.py
```

## Safe-automation notes

- `balance` and `services` actions are free to call.
- `add` actions create paid orders. Protect your automation accordingly — use dry-runs, confirmation prompts, or feature flags before letting production code hit `add`.
- On timeout for an `add` request, don't retry blindly. Use `status` with the previous request's intended payload identifier (track it yourself) to check whether the order was created before re-sending.
- Use the bulk forms (`orders`, `refills`, `refills_status`) whenever you have more than one item to process. Each bulk call accepts up to 100 IDs.

## License

MIT — see [LICENSE](LICENSE).
