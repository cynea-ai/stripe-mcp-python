"""Stripe Invoice tools."""

import json

from stripe import StripeError

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_create, do_get, do_list
from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.stripe_client import stripe_api_call


@mcp.tool(name="stripe_create_invoice", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_create_invoice(params: CreateInvoiceInput) -> str:
    """Create a draft invoice for a customer."""
    return await do_create("Invoice", customer=params.customer_id, description=params.description, metadata=params.metadata)


@mcp.tool(name="stripe_get_invoice", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_invoice(params: GetInvoiceInput) -> str:
    """Retrieve an invoice by ID."""
    return await do_get("Invoice", params.invoice_id, params.response_format, "Invoice")


@mcp.tool(name="stripe_list_invoices", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_invoices(params: ListInvoicesInput) -> str:
    """List invoices with optional customer and status filters."""
    return await do_list("Invoice", params.limit, params.starting_after, params.response_format, "Invoices", customer=params.customer_id, status=params.status)


@mcp.tool(name="stripe_finalize_invoice", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_finalize_invoice(params: InvoiceActionInput) -> str:
    """Finalize a draft invoice so it can be paid."""
    try:
        result = await stripe_api_call("finalize_invoice", "Invoice", id=params.invoice_id)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_void_invoice", annotations={"readOnlyHint": False, "destructiveHint": True, "openWorldHint": True})
async def stripe_void_invoice(params: InvoiceActionInput) -> str:
    """Void an open invoice. This cannot be undone."""
    try:
        result = await stripe_api_call("void_invoice", "Invoice", id=params.invoice_id)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_send_invoice", annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": True})
async def stripe_send_invoice(params: InvoiceActionInput) -> str:
    """Send an open invoice to the customer by email."""
    try:
        result = await stripe_api_call("send_invoice", "Invoice", id=params.invoice_id)
        return json.dumps({"success": True, "data": result}, indent=2)
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)
