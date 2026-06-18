"""Tests for payment resource."""

import re

import pytest

from xeroconnect import XeroClient


@pytest.fixture
def client():
    return XeroClient(access_token="test-token", tenant_id="tenant-123")


def test_list_payments(httpx_mock, client):
    httpx_mock.add_response(
        url=re.compile(r"https://api\.xero\.com/api\.xro/2\.0/Payments"),
        method="GET",
        json={"Payments": [{"PaymentID": "pay-1"}]},
    )

    result = client.payments.list(page=1)

    assert len(result["Payments"]) == 1

    request = httpx_mock.get_request()
    assert request.url.params["page"] == "1"


def test_list_payments_with_filters(httpx_mock, client):
    httpx_mock.add_response(
        url=re.compile(r"https://api\.xero\.com/api\.xro/2\.0/Payments"),
        method="GET",
        json={"Payments": []},
    )

    client.payments.list(where="Status==\"AUTHORISED\"", order="Date DESC", page_size=50)

    request = httpx_mock.get_request()
    assert request.url.params["where"] == 'Status=="AUTHORISED"'
    assert request.url.params["order"] == "Date DESC"
    assert request.url.params["pageSize"] == "50"


def test_get_payment(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Payments/pay-abc",
        method="GET",
        json={"Payments": [{"PaymentID": "pay-abc"}]},
    )

    result = client.payments.get("pay-abc")

    assert result["Payments"][0]["PaymentID"] == "pay-abc"
