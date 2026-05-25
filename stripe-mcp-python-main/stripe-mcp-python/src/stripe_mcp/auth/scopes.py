"""OAuth scope definitions and tool-level access control."""

from __future__ import annotations

SCOPE_DEFINITIONS: dict[str, str] = {
    "stripe:read": "Read-only access (list, get, search)",
    "stripe:write": "Create and update operations",
    "stripe:delete": "Destructive operations (delete, void, cancel)",
    "stripe:admin": "Full access to all tools",
}

TOOL_SCOPES: dict[str, list[str]] = {
    # Customers
    "stripe_list_customers": ["stripe:read"],
    "stripe_get_customer": ["stripe:read"],
    "stripe_search_customers": ["stripe:read"],
    "stripe_create_customer": ["stripe:write"],
    "stripe_update_customer": ["stripe:write"],
    "stripe_delete_customer": ["stripe:delete"],
    # Products
    "stripe_list_products": ["stripe:read"],
    "stripe_get_product": ["stripe:read"],
    "stripe_create_product": ["stripe:write"],
    "stripe_update_product": ["stripe:write"],
    "stripe_create_price": ["stripe:write"],
    "stripe_list_prices": ["stripe:read"],
    # Payments
    "stripe_create_payment_intent": ["stripe:write"],
    "stripe_get_payment_intent": ["stripe:read"],
    "stripe_list_payment_intents": ["stripe:read"],
    "stripe_confirm_payment_intent": ["stripe:write"],
    "stripe_cancel_payment_intent": ["stripe:delete"],
    # Subscriptions
    "stripe_create_subscription": ["stripe:write"],
    "stripe_get_subscription": ["stripe:read"],
    "stripe_list_subscriptions": ["stripe:read"],
    "stripe_update_subscription": ["stripe:write"],
    "stripe_cancel_subscription": ["stripe:delete"],
    # Invoices
    "stripe_create_invoice": ["stripe:write"],
    "stripe_get_invoice": ["stripe:read"],
    "stripe_list_invoices": ["stripe:read"],
    "stripe_finalize_invoice": ["stripe:write"],
    "stripe_void_invoice": ["stripe:delete"],
    "stripe_send_invoice": ["stripe:write"],
    # Refunds
    "stripe_create_refund": ["stripe:delete"],
    "stripe_get_refund": ["stripe:read"],
    "stripe_list_refunds": ["stripe:read"],
    # Balance
    "stripe_get_balance": ["stripe:read"],
    "stripe_list_balance_transactions": ["stripe:read"],
    "stripe_list_payouts": ["stripe:read"],
    # Payment Links
    "stripe_create_payment_link": ["stripe:write"],
    "stripe_list_payment_links": ["stripe:read"],
    # Disputes
    "stripe_list_disputes": ["stripe:read"],
    "stripe_get_dispute": ["stripe:read"],
    # Coupons
    "stripe_create_coupon": ["stripe:write"],
    "stripe_list_coupons": ["stripe:read"],
    "stripe_create_promotion_code": ["stripe:write"],
}


def check_scope(tool_name: str, user_scopes: list[str]) -> bool:
    """Check if user has required scopes for a tool."""
    if "stripe:admin" in user_scopes:
        return True
    required = TOOL_SCOPES.get(tool_name, ["stripe:admin"])
    return any(scope in user_scopes for scope in required)
