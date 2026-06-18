"""Tests for report resource."""

import re

import pytest

from xeroconnect import XeroClient


@pytest.fixture
def client():
    return XeroClient(access_token="test-token", tenant_id="tenant-123")


def test_profit_and_loss(httpx_mock, client):
    httpx_mock.add_response(
        url=re.compile(r"https://api\.xero\.com/api\.xro/2\.0/Reports/ProfitAndLoss"),
        method="GET",
        json={"Reports": [{"ReportName": "Profit and Loss"}]},
    )

    result = client.reports.profit_and_loss(
        from_date="2026-01-01",
        to_date="2026-01-31",
    )

    assert result["Reports"][0]["ReportName"] == "Profit and Loss"

    request = httpx_mock.get_request()
    assert request.url.params["fromDate"] == "2026-01-01"
    assert request.url.params["toDate"] == "2026-01-31"


def test_profit_and_loss_with_tracking(httpx_mock, client):
    httpx_mock.add_response(
        url=re.compile(r"https://api\.xero\.com/api\.xro/2\.0/Reports/ProfitAndLoss"),
        method="GET",
        json={"Reports": []},
    )

    client.reports.profit_and_loss(
        from_date="2026-01-01",
        to_date="2026-01-31",
        periods=3,
        timeframe="MONTH",
        tracking_category_id="cat-1",
        tracking_option_id="opt-1",
        tracking_category_id2="cat-2",
        tracking_option_id2="opt-2",
    )

    request = httpx_mock.get_request()
    params = request.url.params
    assert params["periods"] == "3"
    assert params["timeframe"] == "MONTH"
    assert params["trackingCategoryID"] == "cat-1"
    assert params["trackingOptionID"] == "opt-1"
    assert params["trackingCategoryID2"] == "cat-2"
    assert params["trackingOptionID2"] == "opt-2"


def test_profit_and_loss_layout_params(httpx_mock, client):
    httpx_mock.add_response(
        url=re.compile(r"https://api\.xero\.com/api\.xro/2\.0/Reports/ProfitAndLoss"),
        method="GET",
        json={"Reports": []},
    )

    client.reports.profit_and_loss(
        from_date="2026-01-01",
        to_date="2026-01-31",
        standard_layout=True,
        payments_only=False,
    )

    params = httpx_mock.get_request().url.params
    assert params["standardLayout"] == "true"
    assert params["paymentsOnly"] == "false"
