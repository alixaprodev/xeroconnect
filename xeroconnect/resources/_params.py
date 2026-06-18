"""Shared query parameter builders for list endpoints."""

from __future__ import annotations

from typing import Any


def build_list_params(
    *,
    where: str | None = None,
    order: str | None = None,
    page: int | None = None,
    page_size: int | None = None,
    offset: int | None = None,
) -> dict[str, Any] | None:
    params: dict[str, Any] = {}
    if where is not None:
        params["where"] = where
    if order is not None:
        params["order"] = order
    if page is not None:
        params["page"] = page
    if page_size is not None:
        params["pageSize"] = page_size
    if offset is not None:
        params["offset"] = offset
    return params or None
