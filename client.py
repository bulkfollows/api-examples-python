"""
BulkFollowsClient — Python wrapper for the BulkFollows API.

Usage:
    from client import BulkFollowsClient
    client = BulkFollowsClient()  # reads BULKFOLLOWS_API_KEY from env
    print(client.balance())

API reference: https://github.com/BulkFollows/api-docs
"""

import os
from typing import Any

import requests


class BulkFollowsAPIError(Exception):
    """Raised when the API returns an error payload."""


class BulkFollowsClient:
    DEFAULT_ENDPOINT = "https://bulkfollows.com/api/v2"
    DEFAULT_TIMEOUT = 30  # seconds

    def __init__(
        self,
        api_key: str | None = None,
        endpoint: str = DEFAULT_ENDPOINT,
        timeout: int = DEFAULT_TIMEOUT,
        session: requests.Session | None = None,
    ):
        self.api_key = api_key or os.environ.get("BULKFOLLOWS_API_KEY")
        if not self.api_key:
            raise ValueError(
                "No API key provided. Pass api_key or set BULKFOLLOWS_API_KEY env var."
            )
        self.endpoint = endpoint
        self.timeout = timeout
        self.session = session or requests.Session()

    def _post(self, **params: Any) -> Any:
        """Low-level POST. Always includes the key. Returns parsed JSON."""
        data = {"key": self.api_key, **params}
        response = self.session.post(self.endpoint, data=data, timeout=self.timeout)
        response.raise_for_status()
        payload = response.json()
        if isinstance(payload, dict) and "error" in payload and len(payload) == 1:
            raise BulkFollowsAPIError(payload["error"])
        return payload

    # ---- Services ----

    def services(self) -> list[dict]:
        """List every service available to this account."""
        return self._post(action="services")

    # ---- Balance ----

    def balance(self) -> dict:
        """Get the account balance and currency."""
        return self._post(action="balance")

    # ---- Orders ----

    def add_order(
        self,
        service: int,
        link: str,
        quantity: int | None = None,
        **extra: Any,
    ) -> dict:
        """Place an order. `extra` covers service-specific params (comments, runs, interval, etc.)."""
        params = {"action": "add", "service": service, "link": link}
        if quantity is not None:
            params["quantity"] = quantity
        params.update(extra)
        return self._post(**params)

    def status(self, order: int) -> dict:
        """Get a single order's status."""
        return self._post(action="status", order=order)

    def status_bulk(self, orders: list[int]) -> dict:
        """Get up to 100 order statuses in one call."""
        if len(orders) > 100:
            raise ValueError("Maximum 100 orders per bulk request")
        return self._post(action="status", orders=",".join(str(o) for o in orders))

    def cancel(self, orders: list[int]) -> list[dict]:
        """Cancel up to 100 orders. Only works on cancellable services."""
        if len(orders) > 100:
            raise ValueError("Maximum 100 orders per cancel request")
        return self._post(action="cancel", orders=",".join(str(o) for o in orders))

    # ---- Refills ----

    def refill(self, order: int) -> dict:
        """Create a refill request for one order."""
        return self._post(action="refill", order=order)

    def refill_bulk(self, orders: list[int]) -> list[dict]:
        """Create refill requests for up to 100 orders."""
        if len(orders) > 100:
            raise ValueError("Maximum 100 orders per refill request")
        return self._post(action="refill", orders=",".join(str(o) for o in orders))

    def refill_status(self, refill: int) -> dict:
        """Check a refill's status."""
        return self._post(action="refill_status", refill=refill)

    def refill_status_bulk(self, refills: list[int]) -> list[dict]:
        """Check up to 100 refill statuses in one call."""
        if len(refills) > 100:
            raise ValueError("Maximum 100 refills per bulk request")
        return self._post(
            action="refill_status", refills=",".join(str(r) for r in refills)
        )
