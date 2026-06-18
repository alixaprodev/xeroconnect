"""Tests for OAuthClient."""

import pytest

from xeroconnect import OAuthClient
from xeroconnect.exceptions import XeroAuthError


@pytest.fixture
def oauth_client():
    return OAuthClient(
        client_id="test-client-id",
        client_secret="test-client-secret",
        redirect_uri="https://example.com/callback",
    )


def test_get_authorization_url(oauth_client):
    url = oauth_client.get_authorization_url(
        scopes=["openid", "profile", "accounting.transactions"],
        state="random-state",
    )
    assert url.startswith("https://login.xero.com/identity/connect/authorize?")
    assert "client_id=test-client-id" in url
    assert "redirect_uri=https%3A%2F%2Fexample.com%2Fcallback" in url
    assert "response_type=code" in url
    assert "scope=openid+profile+accounting.transactions" in url
    assert "state=random-state" in url


def test_get_authorization_url_without_state(oauth_client):
    url = oauth_client.get_authorization_url(scopes=["openid"])
    assert "state=" not in url


def test_exchange_code(httpx_mock, oauth_client):
    httpx_mock.add_response(
        url="https://identity.xero.com/connect/token",
        method="POST",
        json={
            "access_token": "new-access-token",
            "refresh_token": "new-refresh-token",
            "token_type": "Bearer",
            "expires_in": 1800,
        },
    )

    tokens = oauth_client.exchange_code("auth-code")

    assert tokens["access_token"] == "new-access-token"
    assert tokens["refresh_token"] == "new-refresh-token"

    request = httpx_mock.get_request()
    assert request.headers["content-type"] == "application/x-www-form-urlencoded"
    assert request.headers["authorization"].startswith("Basic ")
    body = request.content.decode()
    assert "grant_type=authorization_code" in body
    assert "code=auth-code" in body
    assert "redirect_uri=https%3A%2F%2Fexample.com%2Fcallback" in body


def test_refresh_token(httpx_mock, oauth_client):
    httpx_mock.add_response(
        url="https://identity.xero.com/connect/token",
        method="POST",
        json={
            "access_token": "refreshed-access-token",
            "refresh_token": "refreshed-refresh-token",
            "token_type": "Bearer",
            "expires_in": 1800,
        },
    )

    tokens = oauth_client.refresh_token("old-refresh-token")

    assert tokens["access_token"] == "refreshed-access-token"

    request = httpx_mock.get_request()
    body = request.content.decode()
    assert "grant_type=refresh_token" in body
    assert "refresh_token=old-refresh-token" in body


def test_get_connections(httpx_mock, oauth_client):
    httpx_mock.add_response(
        url="https://api.xero.com/connections",
        method="GET",
        json=[
            {
                "id": "conn-1",
                "tenantId": "tenant-abc",
                "tenantName": "Demo Company",
            }
        ],
    )

    connections = oauth_client.get_connections("access-token")

    assert len(connections) == 1
    assert connections[0]["tenantId"] == "tenant-abc"

    request = httpx_mock.get_request()
    assert request.headers["authorization"] == "Bearer access-token"
    assert "xero-tenant-id" not in request.headers


def test_token_exchange_auth_error(httpx_mock, oauth_client):
    httpx_mock.add_response(
        url="https://identity.xero.com/connect/token",
        method="POST",
        status_code=401,
        json={"error": "invalid_client"},
    )

    with pytest.raises(XeroAuthError) as exc_info:
        oauth_client.exchange_code("bad-code")

    assert exc_info.value.status_code == 401
    assert exc_info.value.endpoint == "https://identity.xero.com/connect/token"


def test_get_tenant_id(httpx_mock, oauth_client):
    httpx_mock.add_response(
        url="https://api.xero.com/connections",
        method="GET",
        json=[
            {"tenantId": "tenant-1", "tenantName": "Org One"},
            {"tenantId": "tenant-2", "tenantName": "Org Two"},
        ],
    )
    httpx_mock.add_response(
        url="https://api.xero.com/connections",
        method="GET",
        json=[
            {"tenantId": "tenant-1", "tenantName": "Org One"},
            {"tenantId": "tenant-2", "tenantName": "Org Two"},
        ],
    )

    assert oauth_client.get_tenant_id("access-token") == "tenant-1"
    assert oauth_client.get_tenant_id("access-token", index=1) == "tenant-2"


def test_get_tenant_id_empty_connections(httpx_mock, oauth_client):
    httpx_mock.add_response(
        url="https://api.xero.com/connections",
        method="GET",
        json=[],
    )

    with pytest.raises(XeroAuthError, match="No Xero organisations connected"):
        oauth_client.get_tenant_id("access-token")
