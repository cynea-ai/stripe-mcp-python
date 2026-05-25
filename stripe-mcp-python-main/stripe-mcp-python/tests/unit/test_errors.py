"""Tests for error handling."""

import json

from stripe import AuthenticationError, InvalidRequestError, RateLimitError

from stripe_mcp.utils.errors import format_stripe_error, handle_unexpected_error


class TestFormatStripeError:
    def test_auth_error(self):
        error = AuthenticationError("Invalid API Key")
        result = json.loads(format_stripe_error(error))
        assert result["error"] is True
        assert result["type"] == "AuthenticationError"
        assert "STRIPE_API_KEY" in result["suggestion"]

    def test_rate_limit(self):
        error = RateLimitError("Too many requests")
        result = json.loads(format_stripe_error(error))
        assert "Rate limit" in result["suggestion"]

    def test_invalid_request(self):
        error = InvalidRequestError("No such customer", param="customer")
        result = json.loads(format_stripe_error(error))
        assert result["param"] == "customer"


class TestHandleUnexpectedError:
    def test_generic(self):
        result = json.loads(handle_unexpected_error(ValueError("bad value")))
        assert result["error"] is True
        assert result["type"] == "ValueError"
        assert "bad value" in result["message"]
