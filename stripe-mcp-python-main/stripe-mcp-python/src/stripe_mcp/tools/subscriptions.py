"""Stripe Subscription tools."""

import json

from stripe import StripeError

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_get, do_list
from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.stripe_client import stripe_api_call


@mcp.tool(name="stripe_create_subscription", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_subscription(params: CreateSubscriptionInput) -> str:
    """Create a subscription for a customer."""
    try:
        create_params: dict = {
            "customer": params.customer_id,
            "items": [{"price": params.price_id}],
        }
        if params.trial_period_days:
            create_params["trial_period_days"] = params.trial_period_days
        if params.metadata:
            create_params["metadata"] = params.metadata
        result = await stripe_api_call("create", "Subscription", **create_params)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_get_subscription", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_subscription(params: GetSubscriptionInput) -> str:
    """Retrieve a subscription by ID."""
    return await do_get("Subscription", params.subscription_id, params.response_format, "Subscription")


@mcp.tool(name="stripe_list_subscriptions", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_subscriptions(params: ListSubscriptionsInput) -> str:
    """List subscriptions with optional customer and status filters."""
    return await do_list("Subscription", params.limit, params.starting_after, params.response_format, "Subscriptions", customer=params.customer_id, status=params.status)


@mcp.tool(name="stripe_update_subscription", annotations={"readOnlyHint": False, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
async def stripe_update_subscription(params: UpdateSubscriptionInput) -> str:
    """Update a subscription (e.g. change price)."""
    try:
        update_params: dict = {}
        if params.price_id:
            update_params["items"] = [{"price": params.price_id}]
        if params.metadata:
            update_params["metadata"] = params.metadata
        if not update_params:
            return json.dumps({"error": True, "message": "No fields to update."}, indent=2)
        result = await stripe_api_call("modify", "Subscription", id=params.subscription_id, **update_params)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_cancel_subscription", annotations={"readOnlyHint": False, "destructiveHint": True, "openWorldHint": True})
async def stripe_cancel_subscription(params: CancelSubscriptionInput) -> str:
    """Cancel a subscription immediately or at period end."""
    try:
        if params.cancel_at_period_end:
            result = await stripe_api_call("modify", "Subscription", id=params.subscription_id, cancel_at_period_end=True)
        else:
            result = await stripe_api_call("cancel", "Subscription", id=params.subscription_id)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)
