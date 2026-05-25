"""Tests for Pydantic input models."""

import pytest
from pydantic import ValidationError

from stripe_mcp.models.inputs import (
    CreateCustomerInput,
    CreatePaymentIntentInput,
    GetCustomerInput,
    ListCustomersInput,
)


class TestGetCustomerInput:
    def test_valid(self):
        m = GetCustomerInput(customer_id="cus_abc123")
        assert m.customer_id == "cus_abc123"

    def test_rejects_invalid_prefix(self):
        with pytest.raises(ValidationError):
            GetCustomerInput(customer_id="sub_abc123")

    def test_rejects_empty(self):
        with pytest.raises(ValidationError):
            GetCustomerInput(customer_id="")


class TestListCustomersInput:
    def test_defaults(self):
        m = ListCustomersInput()
        assert m.limit == 20
        assert m.starting_after is None
        assert m.email is None

    def test_limit_bounds(self):
        with pytest.raises(ValidationError):
            ListCustomersInput(limit=0)
        with pytest.raises(ValidationError):
            ListCustomersInput(limit=101)


class TestCreateCustomerInput:
    def test_all_optional(self):
        m = CreateCustomerInput()
        assert m.email is None
        assert m.name is None

    def test_with_fields(self):
        m = CreateCustomerInput(email="test@example.com", name="Test")
        assert m.email == "test@example.com"

    def test_rejects_extra_fields(self):
        with pytest.raises(ValidationError):
            CreateCustomerInput(bogus_field="nope")


class TestCreatePaymentIntentInput:
    def test_valid(self):
        m = CreatePaymentIntentInput(amount=1000, currency="usd")
        assert m.amount == 1000

    def test_rejects_zero_amount(self):
        with pytest.raises(ValidationError):
            CreatePaymentIntentInput(amount=0, currency="usd")

    def test_rejects_bad_currency(self):
        with pytest.raises(ValidationError):
            CreatePaymentIntentInput(amount=1000, currency="us")
