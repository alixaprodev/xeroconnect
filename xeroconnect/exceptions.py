"""Custom exceptions for XeroConnect."""

from __future__ import annotations


class XeroConnectError(Exception):
    """Base exception for all XeroConnect errors."""

    def __init__(self, message: str = "An error occurred with XeroConnect"):
        self.message = message
        super().__init__(self.message)


class XeroConnectionError(XeroConnectError):
    """Raised when an HTTP request cannot be completed due to network issues."""

    def __init__(
        self,
        message: str = "Connection to Xero failed",
        endpoint: str | None = None,
    ):
        self.endpoint = endpoint
        super().__init__(message)


class XeroAuthError(XeroConnectError):
    """Raised when OAuth or authentication fails."""

    def __init__(
        self,
        message: str = "Authentication failed",
        status_code: int | None = None,
        endpoint: str | None = None,
        response_body: str | None = None,
    ):
        self.status_code = status_code
        self.endpoint = endpoint
        self.response_body = response_body
        super().__init__(message)


class XeroAPIError(XeroConnectError):
    """Raised when a Xero API request fails."""

    def __init__(
        self,
        message: str,
        status_code: int,
        endpoint: str,
        response_body: str | None = None,
        xero_message: str | None = None,
    ):
        self.status_code = status_code
        self.endpoint = endpoint
        self.response_body = response_body
        self.xero_message = xero_message
        super().__init__(message)


class XeroRateLimitError(XeroAPIError):
    """Raised when the Xero API rate limit is exceeded (HTTP 429)."""

    def __init__(
        self,
        message: str = "Xero API rate limit exceeded",
        status_code: int = 429,
        endpoint: str = "",
        response_body: str | None = None,
        xero_message: str | None = None,
        retry_after: int | None = None,
    ):
        self.retry_after = retry_after
        super().__init__(message, status_code, endpoint, response_body, xero_message)


class XeroValidationError(XeroAPIError):
    """Raised when request validation fails (HTTP 400)."""

    def __init__(
        self,
        message: str = "Validation error",
        status_code: int = 400,
        endpoint: str = "",
        response_body: str | None = None,
        xero_message: str | None = None,
        validation_errors: list[str] | None = None,
    ):
        self.validation_errors = validation_errors
        super().__init__(message, status_code, endpoint, response_body, xero_message)
