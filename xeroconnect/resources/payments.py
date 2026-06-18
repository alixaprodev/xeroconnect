"""Payment resource for the Xero Accounting API."""

from __future__ import annotations

from typing import Any

from xeroconnect.transport import XeroTransport

PAYMENTS_PATH = "/api.xro/2.0/Payments"


class PaymentsResource:
    """Access payment endpoints."""

    def __init__(self, transport: XeroTransport):
        self._transport = transport

    def list(
        self,
        *,
        where: str | None = None,
        order: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
    ) -> dict[str, Any]:
        """List payments with optional filtering and pagination."""
        params: dict[str, Any] = {}
        if where is not None:
            params["where"] = where
        if order is not None:
            params["order"] = order
        if page is not None:
            params["page"] = page
        if page_size is not None:
            params["pageSize"] = page_size
        return self._transport.get(PAYMENTS_PATH, params=params or None)
