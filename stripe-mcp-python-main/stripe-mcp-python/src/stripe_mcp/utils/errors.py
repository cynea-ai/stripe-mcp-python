"""Centralized error handling — actionable, LLM-friendly error messages."""

from __future__ import annotations

import json

from stripe import (
    APIConnectionError,
    APIError,
    AuthenticationError,
    CardError,
    IdempotencyError,
    InvalidRequestError,
    RateLimitError,
    StripeError,
)


def format_stripe_error(error: StripeError) -> str:
    """Format a Stripe error into an actionable message."""
    info: dict[str, object] = {
        "error": True,
        "type": type(error).__name__,
        "message": str(error.user_message or error),
    }

    if isinstance(error, AuthenticationError):
        info["suggestion"] = "The Stripe API key is invalid or expired. Check STRIPE_API_KEY."
    elif isinstance(error, RateLimitError):
        info["suggestion"] = "Rate limit exceeded. Wait a moment before retrying."
    elif isinstance(error, InvalidRequestError):
        info["suggestion"] = f"Invalid request: {error.user_message}. Check the parameters."
        info["param"] = error.param
    elif isinstance(error, CardError):
        info["suggestion"] = f"Card error ({error.code}): {error.user_message}."
        info["code"] = error.code
        info["decline_code"] = getattr(error, "decline_code", None)
    elif isinstance(error, IdempotencyError):
        info["suggestion"] = "Idempotency conflict. Use a new idempotency key."
    elif isinstance(error, APIConnectionError):
        info["suggestion"] = "Could not connect to Stripe. Check network and retry."
    elif isinstance(error, APIError):
        info["suggestion"] = "Unexpected Stripe API error. This may be temporary — retry."
        info["http_status"] = error.http_status
    else:
        info["suggestion"] = f"Unexpected error: {type(error).__name__}. Check params and retry."

    return json.dumps(info, indent=2)


def handle_unexpected_error(error: Exception) -> str:
    """Handle non-Stripe exceptions."""
    return json.dumps({
        "error": True,
        "type": type(error).__name__,
        "message": str(error),
        "suggestion": "Unexpected error. Please try again or report this issue.",
    }, indent=2)
