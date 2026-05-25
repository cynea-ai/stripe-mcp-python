"""Stripe Product & Price tools."""

import json

from stripe import StripeError

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_create, do_get, do_list, do_modify
from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.stripe_client import stripe_api_call


@mcp.tool(name="stripe_list_products", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_products(params: ListProductsInput) -> str:
    """List Stripe products with optional active filter."""
    return await do_list("Product", params.limit, params.starting_after, params.response_format, "Products", active=params.active)


@mcp.tool(name="stripe_get_product", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_product(params: GetProductInput) -> str:
    """Retrieve a Stripe product by ID."""
    return await do_get("Product", params.product_id, params.response_format, "Product")


@mcp.tool(name="stripe_create_product", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_product(params: CreateProductInput) -> str:
    """Create a new Stripe product."""
    return await do_create("Product", name=params.name, description=params.description, active=params.active, metadata=params.metadata)


@mcp.tool(name="stripe_update_product", annotations={"readOnlyHint": False, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
async def stripe_update_product(params: UpdateProductInput) -> str:
    """Update a Stripe product."""
    return await do_modify("Product", params.product_id, name=params.name, description=params.description, active=params.active, metadata=params.metadata)


@mcp.tool(name="stripe_create_price", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_price(params: CreatePriceInput) -> str:
    """Create a price for a product."""
    try:
        create_params: dict = {
            "product": params.product_id,
            "unit_amount": params.unit_amount,
            "currency": params.currency,
        }
        if params.recurring_interval:
            recurring: dict = {"interval": params.recurring_interval}
            if params.recurring_interval_count:
                recurring["interval_count"] = params.recurring_interval_count
            create_params["recurring"] = recurring

        result = await stripe_api_call("create", "Price", **create_params)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_list_prices", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_prices(params: ListPricesInput) -> str:
    """List prices with optional product and active filters."""
    return await do_list("Price", params.limit, params.starting_after, params.response_format, "Prices", product=params.product_id, active=params.active)
