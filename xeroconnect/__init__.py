"""XeroConnect — a lightweight Python client for the Xero Accounting API."""

from xeroconnect.client import XeroClient
from xeroconnect.exceptions import (
    XeroAPIError,
    XeroAuthError,
    XeroConnectError,
    XeroConnectionError,
    XeroRateLimitError,
    XeroValidationError,
)
from xeroconnect.filters import date_on_or_after
from xeroconnect.oauth import OAuthClient
from xeroconnect.webhooks import verify_signature

__version__ = "0.2.0"

__all__ = [
    "OAuthClient",
    "XeroAPIError",
    "XeroAuthError",
    "XeroClient",
    "XeroConnectError",
    "XeroConnectionError",
    "XeroRateLimitError",
    "XeroValidationError",
    "__version__",
    "date_on_or_after",
    "verify_signature",
]
