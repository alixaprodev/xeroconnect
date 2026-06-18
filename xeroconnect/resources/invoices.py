"""Invoice resource for the Xero Accounting API."""

from __future__ import annotations

from typing import Any

from xeroconnect.transport import XeroTransport

INVOICES_PATH = "/api.xro/2.0/Invoices"


class InvoicesResource:
    """Access invoice endpoints."""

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
        """List invoices with optional filtering and pagination."""
        params: dict[str, Any] = {}
        if where is not None:
            params["where"] = where
        if order is not None:
            params["order"] = order
        if page is not None:
            params["page"] = page
        if page_size is not None:
            params["pageSize"] = page_size
        return self._transport.get(INVOICES_PATH, params=params or None)

    def get(self, invoice_id: str) -> dict[str, Any]:
        """Get a single invoice by ID."""
        return self._transport.get(f"{INVOICES_PATH}/{invoice_id}")

    def update(self, invoice_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        """Update an invoice. Xero uses POST for updates."""
        return self._transport.post(
            f"{INVOICES_PATH}/{invoice_id}",
            json_body=payload,
        )
