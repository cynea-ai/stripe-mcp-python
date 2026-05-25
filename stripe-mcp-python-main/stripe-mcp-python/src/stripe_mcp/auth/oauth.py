"""OAuth 2.1 Resource Server — RFC 9728 Protected Resource Metadata.

The MCP server acts as a Resource Server that validates tokens
issued by an external Authorization Server (Auth0, Okta, Cognito, etc.).
"""

from __future__ import annotations

from typing import Any

import structlog

from stripe_mcp.auth.scopes import SCOPE_DEFINITIONS

logger = structlog.get_logger()


def get_protected_resource_metadata(
    resource_id: str,
    auth_server_url: str,
    scopes_supported: list[str] | None = None,
) -> dict[str, Any]:
    """Generate RFC 9728 Protected Resource Metadata.

    Served at /.well-known/oauth-protected-resource so MCP clients
    can discover which authorization server to use.
    """
    return {
        "resource": resource_id,
        "authorization_servers": [auth_server_url],
        "scopes_supported": scopes_supported or list(SCOPE_DEFINITIONS.keys()),
        "bearer_methods_supported": ["header"],
        "resource_documentation": "https://github.com/mukanzibruce/stripe-mcp-python",
    }
