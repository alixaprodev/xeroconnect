"""Payment resource for the Xero Accounting API."""

from __future__ import annotations

from typing import Any

from xeroconnect.resources._params import build_list_params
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
        offset: int | None = None,
    ) -> dict[str, Any]:
        """List payments with optional filtering and pagination."""
        return self._transport.get(
            PAYMENTS_PATH,
            params=build_list_params(
                where=where,
                order=order,
                page=page,
                page_size=page_size,
                offset=offset,
            ),
        )

    def get(self, payment_id: str) -> dict[str, Any]:
        """Get a single payment by ID."""
        return self._transport.get(f"{PAYMENTS_PATH}/{payment_id}")
