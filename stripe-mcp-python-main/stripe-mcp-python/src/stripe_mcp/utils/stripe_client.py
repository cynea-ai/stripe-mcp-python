"""Async Stripe API client wrapper with standardized error handling."""

from __future__ import annotations

from typing import Any

import stripe
import structlog
from stripe import StripeError

logger = structlog.get_logger()


async def stripe_api_call(method: str, resource: str, **kwargs: Any) -> dict[str, Any]:
    """Execute a Stripe API call with standardized error handling.

    Args:
        method: Action — 'list', 'retrieve', 'create', 'modify', 'delete', 'search'.
        resource: Stripe resource name (e.g., 'Customer', 'PaymentIntent').
        **kwargs: Arguments passed to the Stripe SDK method.

    Returns:
        Dictionary containing the API response data.

    Raises:
        StripeError: Re-raised after logging.
    """
    resource_class = getattr(stripe, resource, None)
    if resource_class is None:
        raise ValueError(f"Unknown Stripe resource: {resource}")

    api_method = getattr(resource_class, method, None)
    if api_method is None:
        raise ValueError(f"Unknown method '{method}' on Stripe.{resource}")

    logger.debug("stripe_mcp.api_call", method=method, resource=resource)

    try:
        result = api_method(**kwargs)

        # Handle list objects
        if hasattr(result, "data"):
            return {
                "data": [
                    item.to_dict() if hasattr(item, "to_dict") else dict(item)
                    for item in result.data
                ],
                "has_more": getattr(result, "has_more", False),
                "total_count": getattr(result, "total_count", None),
            }

        # Handle single objects
        if hasattr(result, "to_dict"):
            return result.to_dict()

        # Handle delete confirmations etc.
        if isinstance(result, dict):
            return result

        return {"result": str(result)}

    except StripeError:
        raise


async def stripe_search(
    resource: str, query: str, limit: int = 20, page: str | None = None,
) -> dict[str, Any]:
    """Execute a Stripe Search API call.

    Args:
        resource: Stripe resource name (e.g., 'Customer').
        query: Stripe search query string.
        limit: Maximum results to return.
        page: Pagination cursor for next page.

    Returns:
        Dictionary with search results and pagination info.
    """
    resource_class = getattr(stripe, resource, None)
    if resource_class is None:
        raise ValueError(f"Unknown Stripe resource: {resource}")

    search_method = getattr(resource_class, "search", None)
    if search_method is None:
        raise ValueError(f"Stripe.{resource} does not support search")

    params: dict[str, Any] = {"query": query, "limit": limit}
    if page:
        params["page"] = page

    result = search_method(**params)
    return {
        "data": [item.to_dict() for item in result.data],
        "has_more": result.has_more,
        "next_page": getattr(result, "next_page", None),
        "total_count": getattr(result, "total_count", None),
    }
