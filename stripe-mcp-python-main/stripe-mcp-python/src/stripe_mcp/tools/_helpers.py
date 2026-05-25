"""Shared helpers for tool implementations to reduce boilerplate."""

from __future__ import annotations

import json
from typing import Any

from stripe import StripeError

from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.formatting import ResponseFormat, format_response
from stripe_mcp.utils.pagination import build_list_params, format_list_response
from stripe_mcp.utils.stripe_client import stripe_api_call, stripe_search


async def do_list(
    resource: str,
    limit: int = 20,
    starting_after: str | None = None,
    response_format: ResponseFormat = ResponseFormat.JSON,
    title: str = "Results",
    **filters: Any,
) -> str:
    """Generic list operation."""
    try:
        params = build_list_params(limit=limit, starting_after=starting_after, **filters)
        result = await stripe_api_call("list", resource, **params)
        response = format_list_response(result["data"], result["has_more"], result.get("total_count"))
        return format_response(response, format=response_format, title=title)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


async def do_get(
    resource: str,
    id: str,
    response_format: ResponseFormat = ResponseFormat.JSON,
    title: str = "Details",
) -> str:
    """Generic retrieve operation."""
    try:
        result = await stripe_api_call("retrieve", resource, id=id)
        return format_response(result, format=response_format, title=title)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


async def do_create(resource: str, **params: Any) -> str:
    """Generic create operation."""
    try:
        clean = {k: v for k, v in params.items() if v is not None}
        result = await stripe_api_call("create", resource, **clean)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


async def do_modify(resource: str, id: str, **params: Any) -> str:
    """Generic modify operation."""
    try:
        clean = {k: v for k, v in params.items() if v is not None}
        if not clean:
            return json.dumps({"error": True, "message": "No fields to update."}, indent=2)
        result = await stripe_api_call("modify", resource, id=id, **clean)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


async def do_delete(resource: str, id: str) -> str:
    """Generic delete operation."""
    try:
        result = await stripe_api_call("delete", resource, id=id)
        return json.dumps({"success": True, "deleted": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


async def do_search(
    resource: str,
    query: str,
    limit: int = 20,
    response_format: ResponseFormat = ResponseFormat.JSON,
    title: str = "Search Results",
) -> str:
    """Generic search operation."""
    try:
        result = await stripe_search(resource, query, limit)
        response = format_list_response(result["data"], result["has_more"], result.get("total_count"))
        return format_response(response, format=response_format, title=title)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)
