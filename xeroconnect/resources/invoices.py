"""Invoice resource for the Xero Accounting API."""

from __future__ import annotations

from typing import Any

from xeroconnect.resources._params import build_list_params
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
        offset: int | None = None,
    ) -> dict[str, Any]:
        """List invoices with optional filtering and pagination."""
        return self._transport.get(
            INVOICES_PATH,
            params=build_list_params(
                where=where,
                order=order,
                page=page,
                page_size=page_size,
                offset=offset,
            ),
        )

    def get(self, invoice_id: str) -> dict[str, Any]:
        """Get a single invoice by ID."""
        return self._transport.get(f"{INVOICES_PATH}/{invoice_id}")

    def update(
        self,
        invoice_id: str,
        payload: dict[str, Any],
        *,
        wrap: bool = True,
    ) -> dict[str, Any]:
        """Update an invoice. Xero uses POST for updates."""
        if wrap and "Invoices" not in payload:
            payload = {"Invoices": [payload]}
        return self._transport.post(
            f"{INVOICES_PATH}/{invoice_id}",
            json_body=payload,
        )
