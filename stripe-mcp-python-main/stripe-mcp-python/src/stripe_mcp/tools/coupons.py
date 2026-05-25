"""Stripe Coupon & Promotion Code tools."""

import json

from stripe import StripeError

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_list
from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.stripe_client import stripe_api_call


@mcp.tool(name="stripe_create_coupon", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_coupon(params: CreateCouponInput) -> str:
    """Create a discount coupon (percent or fixed amount)."""
    try:
        create_params: dict = {"duration": params.duration}
        if params.percent_off is not None:
            create_params["percent_off"] = params.percent_off
        if params.amount_off is not None:
            create_params["amount_off"] = params.amount_off
            if params.currency:
                create_params["currency"] = params.currency
        if params.duration_in_months:
            create_params["duration_in_months"] = params.duration_in_months
        if params.name:
            create_params["name"] = params.name
        result = await stripe_api_call("create", "Coupon", **create_params)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_list_coupons", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_coupons(params: ListCouponsInput) -> str:
    """List coupons."""
    return await do_list("Coupon", params.limit, params.starting_after, params.response_format, "Coupons")


@mcp.tool(name="stripe_create_promotion_code", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_promotion_code(params: CreatePromotionCodeInput) -> str:
    """Create a customer-facing promotion code for a coupon."""
    try:
        create_params: dict = {"coupon": params.coupon_id}
        if params.code:
            create_params["code"] = params.code
        if params.max_redemptions:
            create_params["max_redemptions"] = params.max_redemptions
        result = await stripe_api_call("create", "PromotionCode", **create_params)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)
