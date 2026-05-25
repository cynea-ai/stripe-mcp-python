"""Stripe Balance & Payout tools."""

from stripe import StripeError

from stripe_mcp.models.inputs import *  # noqa: F403
from stripe_mcp.server import mcp
from stripe_mcp.tools._helpers import do_list
from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error
from stripe_mcp.utils.formatting import format_response
from stripe_mcp.utils.stripe_client import stripe_api_call


@mcp.tool(name="stripe_get_balance", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_get_balance(params: GetBalanceInput) -> str:
    """Retrieve the current Stripe account balance."""
    try:
        result = await stripe_api_call("retrieve", "Balance")
        return format_response(result, format=params.response_format, title="Balance")
    except StripeError as e:
        return format_stripe_error(e)
    except Exception as e:
        return handle_unexpected_error(e)


@mcp.tool(name="stripe_list_balance_transactions", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_balance_transactions(params: ListBalanceTransactionsInput) -> str:
    """List balance transactions with optional type filter."""
    return await do_list("BalanceTransaction", params.limit, params.starting_after, params.response_format, "Balance Transactions", type=params.type)


@mcp.tool(name="stripe_list_payouts", annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": True})
async def stripe_list_payouts(params: ListPayoutsInput) -> str:
    """List payouts with optional status filter."""
    return await do_list("Payout", params.limit, params.starting_after, params.response_format, "Payouts", status=params.status)
