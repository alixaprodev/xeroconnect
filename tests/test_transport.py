"""Tests for transport edge cases."""

import httpx
import pytest

from xeroconnect import XeroClient, XeroAuthError, XeroConnectionError, XeroRateLimitError, XeroValidationError


@pytest.fixture
def client():
    return XeroClient(access_token="test-token", tenant_id="tenant-123")


def test_api_401_raises_auth_error(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=401,
        json={"Message": "Token expired"},
    )

    with pytest.raises(XeroAuthError) as exc_info:
        client.invoices.list()

    assert exc_info.value.status_code == 401


def test_validation_error_includes_field_errors(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=400,
        json={
            "Message": "Validation failed",
            "Elements": [
                {
                    "ValidationErrors": [
                        {"Message": "Invoice number must be unique"}
                    ]
                }
            ],
        },
    )

    with pytest.raises(XeroValidationError) as exc_info:
        client.invoices.list()

    assert exc_info.value.validation_errors == ["Invoice number must be unique"]


def test_rate_limit_includes_retry_after(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=429,
        headers={"Retry-After": "42"},
        json={"Message": "Rate limit exceeded"},
    )

    with pytest.raises(XeroRateLimitError) as exc_info:
        client.invoices.list()

    assert exc_info.value.retry_after == 42


def test_access_token_provider_retries_on_401(httpx_mock):
    calls: list[str] = []

    def provider() -> str:
        if len(calls) == 0:
            calls.append("expired-token")
            return "expired-token"
        return "fresh-token"

    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=401,
        json={"Message": "Token expired"},
    )
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        json={"Invoices": []},
    )

    client = XeroClient(
        access_token="expired-token",
        tenant_id="tenant-123",
        access_token_provider=provider,
    )
    result = client.invoices.list()

    assert result == {"Invoices": []}
    request = httpx_mock.get_requests()[-1]
    assert request.headers["authorization"] == "Bearer fresh-token"


def test_connection_error_on_timeout(httpx_mock, client):
    httpx_mock.add_exception(
        httpx.TimeoutException("timed out"),
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
    )

    with pytest.raises(XeroConnectionError):
        client.invoices.list()


def test_non_json_error_body(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=500,
        text="Internal Server Error",
    )

    with pytest.raises(Exception) as exc_info:
        client.invoices.list()

    assert "500" in str(exc_info.value)
