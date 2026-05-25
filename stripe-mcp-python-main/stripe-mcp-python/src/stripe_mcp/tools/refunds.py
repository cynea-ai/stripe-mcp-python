"""Stripe Refund tools."""

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_create, do_get, do_list


@mcp.tool(name="stripe_create_refund", annotations={"readOnlyHint": False, "destructiveHint": True, "openWorldHint": True})
async def stripe_create_refund(params: CreateRefundInput) -> str:
    """Create a refund for a PaymentIntent. Omit amount for full refund."""
    return await do_create("Refund", payment_intent=params.payment_intent_id, amount=params.amount, reason=params.reason)


@mcp.tool(name="stripe_get_refund", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_refund(params: GetRefundInput) -> str:
    """Retrieve a refund by ID."""
    return await do_get("Refund", params.refund_id, params.response_format, "Refund")


@mcp.tool(name="stripe_list_refunds", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_refunds(params: ListRefundsInput) -> str:
    """List refunds with optional PaymentIntent filter."""
    return await do_list("Refund", params.limit, params.starting_after, params.response_format, "Refunds", payment_intent=params.payment_intent_id)
