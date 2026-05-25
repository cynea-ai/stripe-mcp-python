"""Stripe MCP Server — FastMCP server initialization and configuration.

This module creates and configures the MCP server with lifespan management,
Stripe SDK initialization, and tool registration.
"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from typing import Any, AsyncIterator

import stripe
import structlog
from mcp.server.fastmcp import FastMCP
from pydantic_settings import BaseSettings, SettingsConfigDict

logger = structlog.get_logger()


class StripeSettings(BaseSettings):
    """Server configuration loaded from environment variables."""

    model_config = SettingsConfigDict(env_prefix="STRIPE_MCP_", env_file=".env")

    # Stripe API
    stripe_api_key: str = os.getenv("STRIPE_API_KEY", "")
    stripe_api_version: str = "2024-12-18.acacia"

    # Server
    transport: str = "stdio"
    host: str = "127.0.0.1"
    port: int = 8000

    # OAuth 2.1 (optional)
    auth_server_url: str | None = None
    resource_id: str | None = None
    required_audience: str | None = None
    required_scopes: str | None = None
    jwks_uri: str | None = None

    @property
    def is_oauth_enabled(self) -> bool:
        return self.auth_server_url is not None and self.resource_id is not None


@asynccontextmanager
async def server_lifespan(server: FastMCP) -> AsyncIterator[dict[str, Any]]:
    """Manage resources that persist across the server's lifetime."""
    settings = StripeSettings()
    stripe.api_key = settings.stripe_api_key
    stripe.api_version = settings.stripe_api_version

    logger.info(
        "stripe_mcp.startup",
        transport=settings.transport,
        oauth_enabled=settings.is_oauth_enabled,
        api_version=settings.stripe_api_version,
    )

    yield {"settings": settings, "stripe": stripe}

    logger.info("stripe_mcp.shutdown")


# Global server instance — tools register against this via @mcp.tool()
mcp = FastMCP("stripe_mcp", lifespan=server_lifespan)


def get_mcp() -> FastMCP:
    """Return the global MCP server instance."""
    return mcp
