"""Contact resource for the Xero Accounting API."""

from __future__ import annotations

from typing import Any

from xeroconnect.resources._params import build_list_params
from xeroconnect.transport import XeroTransport

CONTACTS_PATH = "/api.xro/2.0/Contacts"


class ContactsResource:
    """Access contact endpoints."""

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
        """List contacts with optional filtering and pagination."""
        return self._transport.get(
            CONTACTS_PATH,
            params=build_list_params(
                where=where,
                order=order,
                page=page,
                page_size=page_size,
                offset=offset,
            ),
        )

    def get(self, contact_id: str) -> dict[str, Any]:
        """Get a single contact by ID."""
        return self._transport.get(f"{CONTACTS_PATH}/{contact_id}")
