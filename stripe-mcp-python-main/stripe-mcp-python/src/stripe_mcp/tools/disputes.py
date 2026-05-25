"""Stripe Dispute tools."""

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_get, do_list


@mcp.tool(name="stripe_list_disputes", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_disputes(params: ListDisputesInput) -> str:
    """List disputes."""
    return await do_list("Dispute", params.limit, params.starting_after, params.response_format, "Disputes")


@mcp.tool(name="stripe_get_dispute", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_dispute(params: GetDisputeInput) -> str:
    """Retrieve a dispute by ID."""
    return await do_get("Dispute", params.dispute_id, params.response_format, "Dispute")
