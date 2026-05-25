"""Stripe Customer tools — CRUD and search."""

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_create, do_delete, do_get, do_list, do_modify, do_search


@mcp.tool(name="stripe_list_customers", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_customers(params: ListCustomersInput) -> str:
    """List Stripe customers with filtering and cursor-based pagination."""
    return await do_list("Customer", params.limit, params.starting_after, params.response_format, "Customers", email=params.email)


@mcp.tool(name="stripe_get_customer", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_customer(params: GetCustomerInput) -> str:
    """Retrieve a single Stripe customer by ID."""
    return await do_get("Customer", params.customer_id, params.response_format, "Customer")


@mcp.tool(name="stripe_create_customer", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_customer(params: CreateCustomerInput) -> str:
    """Create a new Stripe customer."""
    return await do_create("Customer", email=params.email, name=params.name, phone=params.phone, description=params.description, metadata=params.metadata)


@mcp.tool(name="stripe_update_customer", annotations={"readOnlyHint": False, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
async def stripe_update_customer(params: UpdateCustomerInput) -> str:
    """Update an existing Stripe customer."""
    return await do_modify("Customer", params.customer_id, email=params.email, name=params.name, phone=params.phone, description=params.description, metadata=params.metadata)


@mcp.tool(name="stripe_delete_customer", annotations={"readOnlyHint": False, "destructiveHint": True, "openWorldHint": True})
async def stripe_delete_customer(params: DeleteCustomerInput) -> str:
    """Permanently delete a Stripe customer. This cannot be undone."""
    return await do_delete("Customer", params.customer_id)


@mcp.tool(name="stripe_search_customers", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_search_customers(params: SearchCustomersInput) -> str:
    """Search customers using Stripe query syntax (e.g. email:'user@example.com')."""
    return await do_search("Customer", params.query, params.limit, params.response_format, "Customer Search")
