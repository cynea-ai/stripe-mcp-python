"""CLI entry point for the Stripe MCP server."""

from __future__ import annotations

import click


@click.command()
@click.option("--transport", type=click.Choice(["stdio", "http"]), default="stdio",
              help="Transport: 'stdio' for local, 'http' for remote.")
@click.option("--host", default="127.0.0.1", help="Host to bind (HTTP only).")
@click.option("--port", default=8000, help="Port to listen on (HTTP only).")
def main(transport: str, host: str, port: int) -> None:
    """Run the Stripe MCP server."""
    # Import here so tools register against the global mcp instance
    from stripe_mcp.server import mcp  # noqa: F811

    # Import all tool modules to trigger @mcp.tool() registration
    import stripe_mcp.tools.customers  # noqa: F401
    import stripe_mcp.tools.products  # noqa: F401
    import stripe_mcp.tools.payments  # noqa: F401
    import stripe_mcp.tools.subscriptions  # noqa: F401
    import stripe_mcp.tools.invoices  # noqa: F401
    import stripe_mcp.tools.refunds  # noqa: F401
    import stripe_mcp.tools.balance  # noqa: F401
    import stripe_mcp.tools.payment_links  # noqa: F401
    import stripe_mcp.tools.disputes  # noqa: F401
    import stripe_mcp.tools.coupons  # noqa: F401

    if transport == "http":
        # For HTTP, recreate with correct host/port (they're constructor params)
        from stripe_mcp.server import server_lifespan
        from mcp.server.fastmcp import FastMCP

        http_mcp = FastMCP("stripe_mcp", host=host, port=port, lifespan=server_lifespan)

        # Re-register all tools on the new instance
        for tool_name, tool in mcp._tool_manager._tools.items():
            http_mcp._tool_manager._tools[tool_name] = tool

        http_mcp.run(transport="streamable-http")
    else:
        mcp.run()


if __name__ == "__main__":
    main()
