"""Stripe Payment Link tools."""

import json

from stripe import StripeError

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_list
from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.stripe_client import stripe_api_call


@mcp.tool(name="stripe_create_payment_link", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_payment_link(params: CreatePaymentLinkInput) -> str:
    """Create a shareable payment link for a price."""
    try:
        result = await stripe_api_call(
            "create", "PaymentLink",
            line_items=[{"price": params.price_id, "quantity": params.quantity}],
        )
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_list_payment_links", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_payment_links(params: ListPaymentLinksInput) -> str:
    """List payment links."""
    return await do_list("PaymentLink", params.limit, params.starting_after, params.response_format, "Payment Links", active=params.active)
