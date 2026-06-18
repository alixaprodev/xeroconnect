"""OAuth 2.0 helpers for Xero authentication."""

from __future__ import annotations

import base64
from typing import Any
from urllib.parse import urlencode

import httpx

from xeroconnect.exceptions import XeroAuthError
from xeroconnect.transport import (
    API_BASE_URL,
    IDENTITY_BASE_URL,
    LOGIN_BASE_URL,
    _raise_for_status,
)

AUTHORIZE_PATH = "/identity/connect/authorize"
TOKEN_PATH = "/connect/token"
CONNECTIONS_PATH = "/connections"


class OAuthClient:
    """OAuth 2.0 client for Xero authorization and token management."""

    def __init__(
        self,
        client_id: str,
        client_secret: str,
        redirect_uri: str,
        *,
        timeout: float = 30.0,
        client: httpx.Client | None = None,
    ):
        self.client_id = client_id
        self.client_secret = client_secret
        self.redirect_uri = redirect_uri
        self._timeout = timeout
        self._client = client
        self._owns_client = client is None

    def _get_client(self) -> httpx.Client:
        if self._client is None:
            self._client = httpx.Client(timeout=self._timeout)
        return self._client

    def _basic_auth_header(self) -> str:
        credentials = f"{self.client_id}:{self.client_secret}"
        encoded = base64.b64encode(credentials.encode()).decode()
        return f"Basic {encoded}"

    def get_authorization_url(
        self,
        scopes: list[str],
        *,
        state: str | None = None,
    ) -> str:
        """Build the OAuth authorization URL for user login."""
        params: dict[str, str] = {
            "response_type": "code",
            "client_id": self.client_id,
            "redirect_uri": self.redirect_uri,
            "scope": " ".join(scopes),
        }
        if state:
            params["state"] = state
        return f"{LOGIN_BASE_URL}{AUTHORIZE_PATH}?{urlencode(params)}"

    def exchange_code(self, code: str) -> dict[str, Any]:
        """Exchange an authorization code for access and refresh tokens."""
        return self._token_request(
            {
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": self.redirect_uri,
            }
        )

    def refresh_token(self, refresh_token: str) -> dict[str, Any]:
        """Refresh an expired access token."""
        return self._token_request(
            {
                "grant_type": "refresh_token",
                "refresh_token": refresh_token,
            }
        )

    def _token_request(self, data: dict[str, str]) -> dict[str, Any]:
        url = f"{IDENTITY_BASE_URL}{TOKEN_PATH}"
        client = self._get_client()
        response = client.post(
            url,
            headers={
                "Authorization": self._basic_auth_header(),
                "Content-Type": "application/x-www-form-urlencoded",
            },
            data=data,
        )
        _raise_for_status(response, url, auth_error=True)
        return response.json()

    def get_connections(self, access_token: str) -> list[dict[str, Any]]:
        """Fetch connected Xero organisations (tenants) for an access token."""
        url = f"{API_BASE_URL}{CONNECTIONS_PATH}"
        client = self._get_client()
        response = client.get(
            url,
            headers={
                "Authorization": f"Bearer {access_token}",
                "Accept": "application/json",
            },
        )
        _raise_for_status(response, url, auth_error=True)
        return response.json()

    def get_tenant_id(self, access_token: str, *, index: int = 0) -> str:
        """Return the tenant ID for a connected organisation."""
        connections = self.get_connections(access_token)
        if not connections:
            raise XeroAuthError("No Xero organisations connected")
        try:
            return connections[index]["tenantId"]
        except (IndexError, KeyError, TypeError) as exc:
            raise XeroAuthError(
                f"Could not resolve tenant ID at index {index}"
            ) from exc

    def close(self) -> None:
        if self._owns_client and self._client is not None:
            self._client.close()
            self._client = None

    def __enter__(self) -> OAuthClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
