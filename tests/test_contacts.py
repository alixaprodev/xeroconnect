"""Tests for contact resource."""

import pytest

from xeroconnect import XeroClient


@pytest.fixture
def client():
    return XeroClient(access_token="test-token", tenant_id="tenant-123")


def test_get_contact(httpx_mock, client):
    httpx_mock.add_response(
        url="https://api.xero.com/api.xro/2.0/Contacts/contact-abc",
        method="GET",
        json={"Contacts": [{"ContactID": "contact-abc", "Name": "Acme Corp"}]},
    )

    result = client.contacts.get("contact-abc")

    assert result["Contacts"][0]["Name"] == "Acme Corp"

    request = httpx_mock.get_request()
    assert request.headers["xero-tenant-id"] == "tenant-123"
