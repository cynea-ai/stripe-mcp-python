"""Pydantic input models for all Stripe MCP tools."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from stripe_mcp.utils.formatting import ResponseFormat


# ── Base ─────────────────────────────────────────

class PaginatedInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    limit: int = Field(default=20, description="Max results (1-100).", ge=1, le=100)
    starting_after: Optional[str] = Field(default=None, description="Cursor: last item ID from previous page.")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON, description="'json' or 'markdown'.")


# ── Customers ────────────────────────────────────

class ListCustomersInput(PaginatedInput):
    email: Optional[str] = Field(default=None, description="Filter by exact email.")

class GetCustomerInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    customer_id: str = Field(..., description="Customer ID (e.g. 'cus_abc123').", min_length=1, pattern=r"^cus_")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)

class CreateCustomerInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    email: Optional[str] = Field(default=None, description="Email address.")
    name: Optional[str] = Field(default=None, description="Full name.", max_length=256)
    phone: Optional[str] = Field(default=None, description="Phone number.")
    description: Optional[str] = Field(default=None, description="Description.", max_length=500)
    metadata: Optional[dict[str, str]] = Field(default=None, description="Key-value metadata.")

class UpdateCustomerInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    customer_id: str = Field(..., description="Customer ID.", pattern=r"^cus_")
    email: Optional[str] = Field(default=None, description="Updated email.")
    name: Optional[str] = Field(default=None, description="Updated name.", max_length=256)
    phone: Optional[str] = Field(default=None, description="Updated phone.")
    description: Optional[str] = Field(default=None, description="Updated description.")
    metadata: Optional[dict[str, str]] = Field(default=None, description="Updated metadata.")

class DeleteCustomerInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    customer_id: str = Field(..., description="Customer ID to delete.", pattern=r"^cus_")

class SearchCustomersInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    query: str = Field(..., description="Stripe search query (e.g. \"email:'user@example.com'\").", min_length=1)
    limit: int = Field(default=20, ge=1, le=100)
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)


# ── Products & Prices ────────────────────────────

class ListProductsInput(PaginatedInput):
    active: Optional[bool] = Field(default=None, description="Filter by active status.")

class GetProductInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    product_id: str = Field(..., description="Product ID (e.g. 'prod_abc123').", pattern=r"^prod_")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)

class CreateProductInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    name: str = Field(..., description="Product name.", min_length=1, max_length=256)
    description: Optional[str] = Field(default=None, description="Description.", max_length=500)
    active: bool = Field(default=True, description="Whether product is active.")
    metadata: Optional[dict[str, str]] = Field(default=None, description="Metadata.")

class UpdateProductInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    product_id: str = Field(..., description="Product ID.", pattern=r"^prod_")
    name: Optional[str] = Field(default=None, description="Updated name.", max_length=256)
    description: Optional[str] = Field(default=None, description="Updated description.")
    active: Optional[bool] = Field(default=None, description="Updated active status.")
    metadata: Optional[dict[str, str]] = Field(default=None, description="Updated metadata.")

class CreatePriceInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    product_id: str = Field(..., description="Product ID.", pattern=r"^prod_")
    unit_amount: int = Field(..., description="Price in cents (e.g. 1000 = $10.00).", ge=0)
    currency: str = Field(..., description="ISO currency code (e.g. 'usd').", min_length=3, max_length=3)
    recurring_interval: Optional[str] = Field(default=None, description="'day', 'week', 'month', 'year'.")
    recurring_interval_count: Optional[int] = Field(default=None, description="Intervals between billings.", ge=1)

class ListPricesInput(PaginatedInput):
    product_id: Optional[str] = Field(default=None, description="Filter by product.", pattern=r"^prod_")
    active: Optional[bool] = Field(default=None, description="Filter by active.")


# ── Payment Intents ──────────────────────────────

class CreatePaymentIntentInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    amount: int = Field(..., description="Amount in cents.", ge=1)
    currency: str = Field(..., description="ISO currency code.", min_length=3, max_length=3)
    customer_id: Optional[str] = Field(default=None, description="Customer ID.", pattern=r"^cus_")
    description: Optional[str] = Field(default=None, description="Description.", max_length=500)
    metadata: Optional[dict[str, str]] = Field(default=None, description="Metadata.")

class GetPaymentIntentInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    payment_intent_id: str = Field(..., description="PaymentIntent ID (e.g. 'pi_abc123').", pattern=r"^pi_")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)

class ListPaymentIntentsInput(PaginatedInput):
    customer_id: Optional[str] = Field(default=None, description="Filter by customer.", pattern=r"^cus_")

class ConfirmPaymentIntentInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    payment_intent_id: str = Field(..., description="PaymentIntent ID to confirm.", pattern=r"^pi_")

class CancelPaymentIntentInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    payment_intent_id: str = Field(..., description="PaymentIntent ID to cancel.", pattern=r"^pi_")


# ── Subscriptions ────────────────────────────────

class CreateSubscriptionInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    customer_id: str = Field(..., description="Customer ID.", pattern=r"^cus_")
    price_id: str = Field(..., description="Price ID.", pattern=r"^price_")
    trial_period_days: Optional[int] = Field(default=None, description="Trial days.", ge=1)
    metadata: Optional[dict[str, str]] = Field(default=None, description="Metadata.")

class GetSubscriptionInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    subscription_id: str = Field(..., description="Subscription ID.", pattern=r"^sub_")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)

class ListSubscriptionsInput(PaginatedInput):
    customer_id: Optional[str] = Field(default=None, description="Filter by customer.", pattern=r"^cus_")
    status: Optional[str] = Field(default=None, description="'active', 'past_due', 'canceled', 'trialing', 'all'.")

class UpdateSubscriptionInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    subscription_id: str = Field(..., description="Subscription ID.", pattern=r"^sub_")
    price_id: Optional[str] = Field(default=None, description="New price ID.", pattern=r"^price_")
    metadata: Optional[dict[str, str]] = Field(default=None, description="Updated metadata.")

class CancelSubscriptionInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    subscription_id: str = Field(..., description="Subscription ID.", pattern=r"^sub_")
    cancel_at_period_end: bool = Field(default=True, description="True = cancel at period end, False = immediately.")


# ── Invoices ─────────────────────────────────────

class CreateInvoiceInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    customer_id: str = Field(..., description="Customer ID.", pattern=r"^cus_")
    description: Optional[str] = Field(default=None, description="Invoice description.")
    metadata: Optional[dict[str, str]] = Field(default=None, description="Metadata.")

class GetInvoiceInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    invoice_id: str = Field(..., description="Invoice ID.", pattern=r"^in_")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)

class ListInvoicesInput(PaginatedInput):
    customer_id: Optional[str] = Field(default=None, description="Filter by customer.", pattern=r"^cus_")
    status: Optional[str] = Field(default=None, description="'draft', 'open', 'paid', 'void', 'uncollectible'.")

class InvoiceActionInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    invoice_id: str = Field(..., description="Invoice ID.", pattern=r"^in_")


# ── Refunds ──────────────────────────────────────

class CreateRefundInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    payment_intent_id: str = Field(..., description="PaymentIntent ID to refund.", pattern=r"^pi_")
    amount: Optional[int] = Field(default=None, description="Partial refund amount in cents. Omit for full.", ge=1)
    reason: Optional[str] = Field(default=None, description="'duplicate', 'fraudulent', 'requested_by_customer'.")

class GetRefundInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    refund_id: str = Field(..., description="Refund ID.", pattern=r"^re_")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)

class ListRefundsInput(PaginatedInput):
    payment_intent_id: Optional[str] = Field(default=None, description="Filter by PaymentIntent.", pattern=r"^pi_")


# ── Balance ──────────────────────────────────────

class GetBalanceInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)

class ListBalanceTransactionsInput(PaginatedInput):
    type: Optional[str] = Field(default=None, description="'charge', 'refund', 'payout', 'transfer', etc.")

class ListPayoutsInput(PaginatedInput):
    status: Optional[str] = Field(default=None, description="'pending', 'paid', 'failed', 'canceled'.")


# ── Payment Links ────────────────────────────────

class CreatePaymentLinkInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    price_id: str = Field(..., description="Price ID.", pattern=r"^price_")
    quantity: int = Field(default=1, description="Quantity.", ge=1)

class ListPaymentLinksInput(PaginatedInput):
    active: Optional[bool] = Field(default=None, description="Filter by active.")


# ── Disputes ─────────────────────────────────────

class ListDisputesInput(PaginatedInput):
    pass

class GetDisputeInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    dispute_id: str = Field(..., description="Dispute ID.", pattern=r"^dp_")
    response_format: ResponseFormat = Field(default=ResponseFormat.JSON)


# ── Coupons & Promotions ────────────────────────

class CreateCouponInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    percent_off: Optional[float] = Field(default=None, description="Percent discount (1-100).", ge=1, le=100)
    amount_off: Optional[int] = Field(default=None, description="Fixed discount in cents.", ge=1)
    currency: Optional[str] = Field(default=None, description="Currency (required if amount_off set).")
    duration: str = Field(..., description="'once', 'repeating', 'forever'.")
    duration_in_months: Optional[int] = Field(default=None, description="Months for 'repeating'.", ge=1)
    name: Optional[str] = Field(default=None, description="Display name.")

class ListCouponsInput(PaginatedInput):
    pass

class CreatePromotionCodeInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    coupon_id: str = Field(..., description="Coupon ID.")
    code: Optional[str] = Field(default=None, description="Custom code. Omit for auto-generated.", max_length=500)
    max_redemptions: Optional[int] = Field(default=None, description="Max redemptions.", ge=1)
