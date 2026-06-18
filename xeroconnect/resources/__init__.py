"""Xero API resource modules."""

from xeroconnect.resources.contacts import ContactsResource
from xeroconnect.resources.invoices import InvoicesResource
from xeroconnect.resources.payments import PaymentsResource
from xeroconnect.resources.reports import ReportsResource

__all__ = [
    "ContactsResource",
    "InvoicesResource",
    "PaymentsResource",
    "ReportsResource",
]
