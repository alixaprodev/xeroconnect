"""Tests for XeroClient and transport layer."""

import pytest

from xeroconnect import (
    XeroAPIError,
    XeroClient,
    XeroConnectError,
    XeroConnectionError,
    XeroRateLimitError,
    XeroValidationError,
)


@pytest.fixture
def client():
    return XeroClient(access_token="test-token", tenant_id="tenant-123")


def test_public_exception_exports():
    assert issubclass(XeroAPIError, XeroConnectError)
    assert issubclass(XeroRateLimitError, XeroAPIError)
    assert issubclass(XeroValidationError, XeroAPIError)


def test_headers_include_tenant_id(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        json={"Invoices": []},
    )

    client.invoices.list()

    request = httpx_mock.get_request()
    assert request.headers["authorization"] == "Bearer test-token"
    assert request.headers["xero-tenant-id"] == "tenant-123"
    assert request.headers["accept"] == "application/json"
    assert request.headers["content-type"] == "application/json"


def test_api_error_raises_exception(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=500,
        json={"Message": "Internal server error"},
    )

    with pytest.raises(XeroAPIError) as exc_info:
        client.invoices.list()

    assert exc_info.value.status_code == 500
    assert exc_info.value.xero_message == "Internal server error"
    assert "api.xero.com" in exc_info.value.endpoint


def test_validation_error(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=400,
        json={"Message": "Invalid query"},
    )

    with pytest.raises(XeroValidationError) as exc_info:
        client.invoices.list()

    assert exc_info.value.status_code == 400


def test_rate_limit_error(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        status_code=429,
        json={"Message": "Rate limit exceeded"},
    )

    with pytest.raises(XeroRateLimitError) as exc_info:
        client.invoices.list()

    assert exc_info.value.status_code == 429


def test_context_manager(httpx_mock):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        json={"Invoices": []},
    )

    with XeroClient(access_token="token", tenant_id="tenant") as client:
        result = client.invoices.list()
        assert result == {"Invoices": []}
