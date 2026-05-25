"""Cursor-based pagination helpers for Stripe list operations."""

from __future__ import annotations

from typing import Any


def build_list_params(
    limit: int = 20,
    starting_after: str | None = None,
    ending_before: str | None = None,
    **filters: Any,
) -> dict[str, Any]:
    """Build pagination parameters for Stripe list API calls."""
    params: dict[str, Any] = {"limit": min(max(limit, 1), 100)}

    if starting_after:
        params["starting_after"] = starting_after
    if ending_before:
        params["ending_before"] = ending_before

    for key, value in filters.items():
        if value is not None:
            params[key] = value

    return params


def format_list_response(
    data: list[dict[str, Any]],
    has_more: bool,
    total_count: int | None = None,
) -> dict[str, Any]:
    """Format a list response with consistent pagination metadata."""
    response: dict[str, Any] = {
        "count": len(data),
        "items": data,
        "has_more": has_more,
    }

    if total_count is not None:
        response["total_count"] = total_count

    if data and has_more:
        response["next_cursor"] = data[-1].get("id")
        response["hint"] = (
            f"More results available. Set starting_after='{data[-1].get('id')}' for next page."
        )

    return response
