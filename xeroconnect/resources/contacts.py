"""Contact resource for the Xero Accounting API."""

from __future__ import annotations

from typing import Any

from xeroconnect.transport import XeroTransport

CONTACTS_PATH = "/api.xro/2.0/Contacts"


class ContactsResource:
    """Access contact endpoints."""

    def __init__(self, transport: XeroTransport):
        self._transport = transport

    def get(self, contact_id: str) -> dict[str, Any]:
        """Get a single contact by ID."""
        return self._transport.get(f"{CONTACTS_PATH}/{contact_id}")
