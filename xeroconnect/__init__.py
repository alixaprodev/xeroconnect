"""XeroConnect — a lightweight Python client for the Xero Accounting API."""

from xeroconnect.client import XeroClient
from xeroconnect.exceptions import (
    XeroAPIError,
    XeroAuthError,
    XeroConnectError,
    XeroRateLimitError,
    XeroValidationError,
)
from xeroconnect.oauth import OAuthClient

__version__ = "0.1.0"

__all__ = [
    "OAuthClient",
    "XeroAPIError",
    "XeroAuthError",
    "XeroClient",
    "XeroConnectError",
    "XeroRateLimitError",
    "XeroValidationError",
    "__version__",
]
