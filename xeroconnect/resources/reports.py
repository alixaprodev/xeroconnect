"""Report resource for the Xero Accounting API."""

from __future__ import annotations

from typing import Any

from xeroconnect.transport import XeroTransport

PROFIT_AND_LOSS_PATH = "/api.xro/2.0/Reports/ProfitAndLoss"


class ReportsResource:
    """Access reporting endpoints."""

    def __init__(self, transport: XeroTransport):
        self._transport = transport

    def profit_and_loss(
        self,
        *,
        from_date: str | None = None,
        to_date: str | None = None,
        periods: int | None = None,
        timeframe: str | None = None,
        tracking_category_id: str | None = None,
        tracking_option_id: str | None = None,
        tracking_category_id2: str | None = None,
        tracking_option_id2: str | None = None,
        standard_layout: bool | None = None,
        payments_only: bool | None = None,
    ) -> dict[str, Any]:
        """Fetch a Profit and Loss report."""
        params: dict[str, Any] = {}
        if from_date is not None:
            params["fromDate"] = from_date
        if to_date is not None:
            params["toDate"] = to_date
        if periods is not None:
            params["periods"] = periods
        if timeframe is not None:
            params["timeframe"] = timeframe
        if tracking_category_id is not None:
            params["trackingCategoryID"] = tracking_category_id
        if tracking_option_id is not None:
            params["trackingOptionID"] = tracking_option_id
        if tracking_category_id2 is not None:
            params["trackingCategoryID2"] = tracking_category_id2
        if tracking_option_id2 is not None:
            params["trackingOptionID2"] = tracking_option_id2
        if standard_layout is not None:
            params["standardLayout"] = str(standard_layout).lower()
        if payments_only is not None:
            params["paymentsOnly"] = str(payments_only).lower()
        return self._transport.get(PROFIT_AND_LOSS_PATH, params=params or None)
