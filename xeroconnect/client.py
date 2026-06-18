"""Main Xero API client."""

from __future__ import annotations

from collections.abc import Callable

import httpx

from xeroconnect.resources.contacts import ContactsResource
from xeroconnect.resources.invoices import InvoicesResource
from xeroconnect.resources.payments import PaymentsResource
from xeroconnect.resources.reports import ReportsResource
from xeroconnect.transport import XeroTransport


class XeroClient:
    """Authenticated client for the Xero Accounting API."""

    def __init__(
        self,
        access_token: str,
        tenant_id: str,
        *,
        timeout: float = 30.0,
        client: httpx.Client | None = None,
        access_token_provider: Callable[[], str] | None = None,
    ):
        self._transport = XeroTransport(
            access_token,
            tenant_id,
            timeout=timeout,
            client=client,
            access_token_provider=access_token_provider,
        )
        self.invoices = InvoicesResource(self._transport)
        self.contacts = ContactsResource(self._transport)
        self.payments = PaymentsResource(self._transport)
        self.reports = ReportsResource(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> XeroClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
