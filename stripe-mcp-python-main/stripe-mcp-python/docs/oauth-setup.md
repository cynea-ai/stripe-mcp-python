# OAuth 2.1 Setup Guide

This guide walks you through configuring OAuth 2.1 authentication for the Stripe MCP server with popular identity providers.

## Overview

The server acts as an **OAuth 2.1 Resource Server** — it validates tokens issued by an external Authorization Server. You bring your own identity provider.

## Auth0

### 1. Create an API in Auth0

1. Go to **Applications → APIs → Create API**
2. Name: `Stripe MCP Server`
3. Identifier: `https://your-stripe-mcp.com` (this becomes your audience)
4. Signing Algorithm: RS256

### 2. Define Permissions (Scopes)

Add these permissions to the API:

| Permission | Description |
|-----------|-------------|
| `stripe:read` | Read-only access |
| `stripe:write` | Create/update operations |
| `stripe:delete` | Destructive operations |
| `stripe:admin` | Full access |

### 3. Configure Environment

```bash
STRIPE_MCP_AUTH_SERVER_URL=https://your-tenant.auth0.com
STRIPE_MCP_RESOURCE_ID=https://your-stripe-mcp.com
STRIPE_MCP_REQUIRED_AUDIENCE=https://your-stripe-mcp.com
STRIPE_MCP_JWKS_URI=https://your-tenant.auth0.com/.well-known/jwks.json
```

## Okta

### 1. Create an Authorization Server

1. Go to **Security → API → Authorization Servers → Add**
2. Name: `Stripe MCP`
3. Audience: `https://your-stripe-mcp.com`

### 2. Add Scopes

Add `stripe:read`, `stripe:write`, `stripe:delete`, `stripe:admin`.

### 3. Configure Environment

```bash
STRIPE_MCP_AUTH_SERVER_URL=https://your-org.okta.com/oauth2/default
STRIPE_MCP_RESOURCE_ID=https://your-stripe-mcp.com
STRIPE_MCP_REQUIRED_AUDIENCE=https://your-stripe-mcp.com
```

## Keycloak

### 1. Create a Realm and Client

1. Create a new realm or use existing
2. Create a client with Access Type: `confidential`
3. Enable Authorization

### 2. Configure Environment

```bash
STRIPE_MCP_AUTH_SERVER_URL=https://your-keycloak.com/realms/your-realm
STRIPE_MCP_RESOURCE_ID=https://your-stripe-mcp.com
STRIPE_MCP_REQUIRED_AUDIENCE=https://your-stripe-mcp.com
```

## Testing the OAuth Flow

Use the MCP Inspector to test:

```bash
npx @modelcontextprotocol/inspector stripe-mcp --transport http --port 8000
```

The inspector will guide you through the OAuth authorization flow.
