"""Tests for invoice resource."""

import re

import pytest

from xeroconnect import XeroClient


@pytest.fixture
def client():
    return XeroClient(access_token="test-token", tenant_id="tenant-123")


def test_list_invoices(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices",
        method="GET",
        json={"Invoices": [{"InvoiceID": "inv-1"}]},
    )

    result = client.invoices.list()

    assert len(result["Invoices"]) == 1
    assert result["Invoices"][0]["InvoiceID"] == "inv-1"


def test_list_invoices_with_params(httpx_mock, client):
    httpx_mock.add_response(
        url=re.compile(r"https://api\.xero\.com/api\.xro/2\.0/Invoices"),
        method="GET",
        json={"Invoices": []},
    )

    client.invoices.list(
        where="Date >= DateTime(2026, 1, 1)",
        order="Date DESC",
        page=1,
        page_size=100,
    )

    request = httpx_mock.get_request()
    assert request.url.params["where"] == "Date >= DateTime(2026, 1, 1)"
    assert request.url.params["order"] == "Date DESC"
    assert request.url.params["page"] == "1"
    assert request.url.params["pageSize"] == "100"


def test_get_invoice(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices/inv-abc",
        method="GET",
        json={"Invoices": [{"InvoiceID": "inv-abc", "InvoiceNumber": "INV-001"}]},
    )

    result = client.invoices.get("inv-abc")

    assert result["Invoices"][0]["InvoiceNumber"] == "INV-001"


def test_update_invoice(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices/inv-abc",
        method="POST",
        json={"Invoices": [{"InvoiceID": "inv-abc", "Status": "AUTHORISED"}]},
    )

    payload = {"Invoices": [{"InvoiceID": "inv-abc", "Status": "AUTHORISED"}]}
    result = client.invoices.update("inv-abc", payload)

    assert result["Invoices"][0]["Status"] == "AUTHORISED"

    request = httpx_mock.get_request()
    assert request.method == "POST"
    import json

    assert json.loads(request.content) == payload


def test_update_invoice_with_wrap(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Invoices/inv-abc",
        method="POST",
        json={"Invoices": [{"InvoiceID": "inv-abc", "Status": "AUTHORISED"}]},
    )

    client.invoices.update(
        "inv-abc",
        {"InvoiceID": "inv-abc", "Status": "AUTHORISED"},
        wrap=True,
    )

    import json

    request = httpx_mock.get_request()
    body = json.loads(request.content)
    assert body == {"Invoices": [{"InvoiceID": "inv-abc", "Status": "AUTHORISED"}]}


def test_list_invoices_with_offset(httpx_mock, client):
    httpx_mock.add_response(
        url=re.compile(r"https://api\.xero\.com/api\.xro/2\.0/Invoices"),
        method="GET",
        json={"Invoices": []},
    )

    client.invoices.list(offset=100)

    request = httpx_mock.get_request()
    assert request.url.params["offset"] == "100"
