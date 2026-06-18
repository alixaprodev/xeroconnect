"""HTTP transport layer for Xero API requests."""

from __future__ import annotations

import json
from typing import Any

import httpx

from xeroconnect.exceptions import (
    XeroAPIError,
    XeroAuthError,
    XeroRateLimitError,
    XeroValidationError,
)

API_BASE_URL = "https://api.xero.com"
IDENTITY_BASE_URL = "https://identity.xero.com"
LOGIN_BASE_URL = "https://login.xero.com"


def _extract_xero_message(body: str | None) -> str | None:
    if not body:
        return None
    try:
        data = json.loads(body)
    except (json.JSONDecodeError, TypeError):
        return None
    if isinstance(data, dict):
        if "Message" in data:
            return str(data["Message"])
        if "error_description" in data:
            return str(data["error_description"])
        if "error" in data:
            return str(data["error"])
    return None


def _raise_for_status(
    response: httpx.Response,
    endpoint: str,
    *,
    auth_error: bool = False,
) -> None:
    if response.is_success:
        return

    body = response.text
    xero_message = _extract_xero_message(body)
    message = xero_message or f"Request failed with status {response.status_code}"

    if auth_error:
        raise XeroAuthError(
            message=message,
            status_code=response.status_code,
            endpoint=endpoint,
            response_body=body,
        )

    if response.status_code == 429:
        raise XeroRateLimitError(
            message=message,
            status_code=response.status_code,
            endpoint=endpoint,
            response_body=body,
            xero_message=xero_message,
        )

    if response.status_code == 400:
        raise XeroValidationError(
            message=message,
            status_code=response.status_code,
            endpoint=endpoint,
            response_body=body,
            xero_message=xero_message,
        )

    raise XeroAPIError(
        message=message,
        status_code=response.status_code,
        endpoint=endpoint,
        response_body=body,
        xero_message=xero_message,
    )


class XeroTransport:
    """Shared HTTP client for authenticated Xero API requests."""

    def __init__(
        self,
        access_token: str,
        tenant_id: str,
        *,
        timeout: float = 30.0,
        client: httpx.Client | None = None,
    ):
        self._access_token = access_token
        self._tenant_id = tenant_id
        self._timeout = timeout
        self._client = client
        self._owns_client = client is None

    def _get_client(self) -> httpx.Client:
        if self._client is None:
            self._client = httpx.Client(timeout=self._timeout)
        return self._client

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self._access_token}",
            "xero-tenant-id": self._tenant_id,
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        url = f"{API_BASE_URL}{path}"
        client = self._get_client()
        response = client.request(
            method,
            url,
            headers=self._headers(),
            params=params,
            json=json_body,
        )
        _raise_for_status(response, url)
        if not response.content:
            return {}
        return response.json()

    def get(self, path: str, *, params: dict[str, Any] | None = None) -> dict[str, Any]:
        return self.request("GET", path, params=params)

    def post(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.request("POST", path, params=params, json_body=json_body)

    def close(self) -> None:
        if self._owns_client and self._client is not None:
            self._client.close()
            self._client = None

    def __enter__(self) -> XeroTransport:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
