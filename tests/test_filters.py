"""Tests for query filter helpers."""

from datetime import date

from xeroconnect import date_on_or_after


def test_date_on_or_after():
    assert date_on_or_after(date(2026, 1, 15)) == "Date >= DateTime(2026, 1, 15)"
