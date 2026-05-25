"""Stripe PaymentIntent tools."""

import json

from stripe import StripeError

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_get, do_list
from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.stripe_client import stripe_api_call


@mcp.tool(name="stripe_create_payment_intent", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_payment_intent(params: CreatePaymentIntentInput) -> str:
    """Create a PaymentIntent to collect a payment."""
    try:
        create_params: dict = {"amount": params.amount, "currency": params.currency}
        if params.customer_id:
            create_params["customer"] = params.customer_id
        if params.description:
            create_params["description"] = params.description
        if params.metadata:
            create_params["metadata"] = params.metadata
        result = await stripe_api_call("create", "PaymentIntent", **create_params)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_get_payment_intent", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_payment_intent(params: GetPaymentIntentInput) -> str:
    """Retrieve a PaymentIntent by ID."""
    return await do_get("PaymentIntent", params.payment_intent_id, params.response_format, "PaymentIntent")


@mcp.tool(name="stripe_list_payment_intents", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_payment_intents(params: ListPaymentIntentsInput) -> str:
    """List PaymentIntents with optional customer filter."""
    return await do_list("PaymentIntent", params.limit, params.starting_after, params.response_format, "PaymentIntents", customer=params.customer_id)


@mcp.tool(name="stripe_confirm_payment_intent", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_confirm_payment_intent(params: ConfirmPaymentIntentInput) -> str:
    """Confirm a PaymentIntent to finalize the payment."""
    try:
        result = await stripe_api_call("confirm", "PaymentIntent", id=params.payment_intent_id)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_cancel_payment_intent", annotations={"readOnlyHint": False, "destructiveHint": True, "openWorldHint": True})
async def stripe_cancel_payment_intent(params: CancelPaymentIntentInput) -> str:
    """Cancel a PaymentIntent."""
    try:
        result = await stripe_api_call("cancel", "PaymentIntent", id=params.payment_intent_id)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)
