"""Shared test fixtures."""

import pytest


@pytest.fixture
def mock_customer():
    """Sample Stripe customer object."""
    return {
        "id": "cus_test123",
        "object": "customer",
        "email": "test@example.com",
        "name": "Test User",
        "phone": "+1234567890",
        "description": "Test customer",
        "created": 1700000000,
        "metadata": {"plan": "premium"},
        "livemode": False,
    }


@pytest.fixture
def mock_product():
    """Sample Stripe product object."""
    return {
        "id": "prod_test123",
        "object": "product",
        "name": "Test Product",
        "description": "A test product",
        "active": True,
        "created": 1700000000,
        "metadata": {},
    }


@pytest.fixture
def mock_payment_intent():
    """Sample Stripe PaymentIntent object."""
    return {
        "id": "pi_test123",
        "object": "payment_intent",
        "amount": 2000,
        "currency": "usd",
        "status": "requires_payment_method",
        "customer": "cus_test123",
        "created": 1700000000,
        "metadata": {},
    }
