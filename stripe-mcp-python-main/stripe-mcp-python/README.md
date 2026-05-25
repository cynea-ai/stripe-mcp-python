# 🔌 Stripe MCP Server (Python)

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MCP Spec](https://img.shields.io/badge/MCP-2025--11--25-green.svg)](https://modelcontextprotocol.io)
[![OAuth 2.1](https://img.shields.io/badge/auth-OAuth%202.1-orange.svg)](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-12)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-pytest-brightgreen.svg)]()

> A **production-grade** Python MCP server for the Stripe API with **OAuth 2.1** authentication, built on the official MCP Python SDK.

Connect any MCP-compatible AI client (Claude, ChatGPT, Cursor, VS Code) to Stripe — manage customers, payments, subscriptions, invoices, and more through natural language.

---

## ✨ Why This Server?

| Feature | Stripe Official (TS) | Community Servers | **This Server** |
|---------|----------------------|-------------------|-----------------|
| Language | TypeScript | Python (basic) | **Python 3.11+** |
| MCP Spec | 2025-03-26 | Various | **2025-11-25** ✅ |
| OAuth 2.1 | Remote only | ❌ API keys | **Full OAuth 2.1** ✅ |
| Tool Coverage | ~20 tools | 5-8 tools | **40+ tools** ✅ |
| Structured Output | ❌ | ❌ | **JSON Schema** ✅ |
| Pagination | Basic | ❌ | **Cursor-based** ✅ |
| Tool Annotations | ❌ | ❌ | **Full annotations** ✅ |
| Test Suite | ❌ | ❌ | **pytest + CI** ✅ |
| Dual Transport | ❌ | stdio only | **stdio + HTTP** ✅ |

---

## 🚀 Quick Start

### Install

```bash
pip install stripe-mcp-python
```

Or with `uv`:

```bash
uv pip install stripe-mcp-python
```

### Run with API Key (Local / stdio)

```bash
export STRIPE_API_KEY=sk_test_...
stripe-mcp
```

### Run with OAuth 2.1 (Remote / HTTP)

```bash
export STRIPE_MCP_AUTH_SERVER_URL=https://your-auth-server.com
export STRIPE_MCP_RESOURCE_ID=https://your-stripe-mcp.com
stripe-mcp --transport http --port 8000
```

### Add to Claude Desktop

```json
{
  "mcpServers": {
    "stripe": {
      "command": "stripe-mcp",
      "env": {
        "STRIPE_API_KEY": "sk_test_..."
      }
    }
  }
}
```

### Add to Cursor / VS Code

```json
{
  "mcpServers": {
    "stripe": {
      "command": "stripe-mcp",
      "args": [],
      "env": {
        "STRIPE_API_KEY": "sk_test_..."
      }
    }
  }
}
```

---

## 🔧 Tools

### Customers
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_list_customers` | List customers with filtering and pagination | `readOnly` |
| `stripe_get_customer` | Retrieve a customer by ID | `readOnly` |
| `stripe_create_customer` | Create a new customer | `destructive: false` |
| `stripe_update_customer` | Update customer details | `destructive: false, idempotent` |
| `stripe_delete_customer` | Delete a customer | `destructive` |
| `stripe_search_customers` | Search customers with Stripe query syntax | `readOnly` |

### Products & Prices
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_list_products` | List products with filtering | `readOnly` |
| `stripe_get_product` | Retrieve a product by ID | `readOnly` |
| `stripe_create_product` | Create a new product | `destructive: false` |
| `stripe_update_product` | Update product details | `destructive: false, idempotent` |
| `stripe_create_price` | Create a price for a product | `destructive: false` |
| `stripe_list_prices` | List prices with filtering | `readOnly` |

### Payment Intents
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_create_payment_intent` | Create a payment intent | `destructive: false` |
| `stripe_get_payment_intent` | Retrieve a payment intent | `readOnly` |
| `stripe_list_payment_intents` | List payment intents | `readOnly` |
| `stripe_confirm_payment_intent` | Confirm a payment intent | `destructive: false` |
| `stripe_cancel_payment_intent` | Cancel a payment intent | `destructive` |

### Subscriptions
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_create_subscription` | Create a subscription | `destructive: false` |
| `stripe_get_subscription` | Retrieve a subscription | `readOnly` |
| `stripe_list_subscriptions` | List subscriptions | `readOnly` |
| `stripe_update_subscription` | Update a subscription | `destructive: false, idempotent` |
| `stripe_cancel_subscription` | Cancel a subscription | `destructive` |

### Invoices
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_create_invoice` | Create an invoice | `destructive: false` |
| `stripe_get_invoice` | Retrieve an invoice | `readOnly` |
| `stripe_list_invoices` | List invoices | `readOnly` |
| `stripe_finalize_invoice` | Finalize a draft invoice | `destructive: false` |
| `stripe_void_invoice` | Void an invoice | `destructive` |
| `stripe_send_invoice` | Send an invoice to a customer | `destructive: false` |

### Payment Links
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_create_payment_link` | Create a payment link | `destructive: false` |
| `stripe_list_payment_links` | List payment links | `readOnly` |

### Refunds
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_create_refund` | Create a refund | `destructive` |
| `stripe_get_refund` | Retrieve a refund | `readOnly` |
| `stripe_list_refunds` | List refunds | `readOnly` |

### Balance & Payouts
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_get_balance` | Retrieve current balance | `readOnly` |
| `stripe_list_balance_transactions` | List balance transactions | `readOnly` |
| `stripe_list_payouts` | List payouts | `readOnly` |

### Disputes
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_list_disputes` | List disputes | `readOnly` |
| `stripe_get_dispute` | Retrieve a dispute | `readOnly` |

### Coupons & Promotion Codes
| Tool | Description | Annotations |
|------|-------------|-------------|
| `stripe_create_coupon` | Create a coupon | `destructive: false` |
| `stripe_list_coupons` | List coupons | `readOnly` |
| `stripe_create_promotion_code` | Create a promotion code | `destructive: false` |

---

## 🔐 OAuth 2.1 Authentication

This server implements the [MCP Authorization Specification (2025-06-18)](https://modelcontextprotocol.io/specification/draft/basic/authorization) as a **Resource Server**, supporting:

- **RFC 9728** — Protected Resource Metadata discovery
- **PKCE** — Proof Key for Code Exchange (required)
- **Dynamic Client Registration** — Per RFC 7591
- **Audience-restricted tokens** — Via `resource` parameter
- **Scope-based access control** — Granular tool permissions

### Scopes

| Scope | Access |
|-------|--------|
| `stripe:read` | All read-only tools (list, get, search) |
| `stripe:write` | Create and update operations |
| `stripe:delete` | Destructive operations (delete, void, cancel) |
| `stripe:admin` | Full access to all tools |

### Configuration

The server supports any OAuth 2.1 / OpenID Connect provider (Auth0, Okta, Cognito, Keycloak, etc.):

```bash
# Required for OAuth mode
STRIPE_MCP_AUTH_SERVER_URL=https://your-provider.com
STRIPE_MCP_RESOURCE_ID=https://your-stripe-mcp.com
STRIPE_MCP_REQUIRED_AUDIENCE=https://your-stripe-mcp.com

# Optional
STRIPE_MCP_REQUIRED_SCOPES=stripe:read,stripe:write
STRIPE_MCP_JWKS_URI=https://your-provider.com/.well-known/jwks.json
```

See [docs/oauth-setup.md](docs/oauth-setup.md) for provider-specific guides.

---

## 🏗️ Architecture

<p align="center">
  <img src="docs/architecture.svg" alt="Architecture Diagram" width="800">
</p>

```
stripe-mcp-python/
├── src/stripe_mcp/
│   ├── __init__.py
│   ├── server.py              # FastMCP server initialization & config
│   ├── cli.py                 # CLI entry point
│   ├── auth/
│   │   ├── oauth.py           # OAuth 2.1 resource server setup
│   │   └── scopes.py          # Scope definitions & enforcement
│   ├── tools/
│   │   ├── customers.py       # Customer CRUD + search
│   │   ├── products.py        # Product & Price tools
│   │   ├── payments.py        # PaymentIntent tools
│   │   ├── subscriptions.py   # Subscription tools
│   │   ├── invoices.py        # Invoice tools
│   │   ├── refunds.py         # Refund tools
│   │   ├── balance.py         # Balance & Payout tools
│   │   ├── payment_links.py   # Payment Link tools
│   │   ├── disputes.py        # Dispute tools
│   │   └── coupons.py         # Coupon & Promotion tools
│   ├── models/
│   │   ├── inputs.py          # Pydantic input models
│   │   └── responses.py       # Structured output models
│   └── utils/
│       ├── stripe_client.py   # Async Stripe API client wrapper
│       ├── errors.py          # Error handling & formatting
│       ├── pagination.py      # Cursor-based pagination helpers
│       └── formatting.py      # Response formatting (JSON/Markdown)
├── tests/
│   ├── unit/                  # Unit tests with mocked Stripe API
│   └── integration/           # Integration tests with Stripe test mode
├── docs/
│   └── oauth-setup.md         # OAuth provider setup guides
├── examples/
│   ├── claude_desktop.json    # Claude Desktop config
│   └── cursor.json            # Cursor config
├── .github/workflows/
│   └── ci.yml                 # GitHub Actions CI/CD
├── pyproject.toml
├── LICENSE
└── README.md
```

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=stripe_mcp --cov-report=html

# Run only unit tests
pytest tests/unit/ -v

# Run integration tests (requires STRIPE_API_KEY with test key)
pytest tests/integration/ -m integration
```

---

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/add-webhook-tools`)
3. Write tests for your changes
4. Ensure all tests pass (`pytest`)
5. Submit a pull request

---

## 📄 License

MIT — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- [Anthropic](https://anthropic.com) — Model Context Protocol specification
- [Stripe](https://stripe.com) — API and Python SDK
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) — Official Python SDK

---

<p align="center">
  Built with ❤️ for the MCP ecosystem<br>
  <a href="https://github.com/mukanzibruce/stripe-mcp-python">⭐ Star this repo</a> if you find it useful!
</p>
