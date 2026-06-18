"""Query filter helpers for Xero API where clauses."""

from __future__ import annotations

from datetime import date, datetime


def date_on_or_after(value: date | datetime) -> str:
    """Build a Xero where clause for records on or after a date."""
    if isinstance(value, datetime):
        value = value.date()
    return f"Date >= DateTime({value.year}, {value.month}, {value.day})"
