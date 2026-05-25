"""Tests for formatting utilities."""

from stripe_mcp.utils.formatting import format_amount, format_timestamp, ResponseFormat, format_response
from stripe_mcp.utils.pagination import build_list_params, format_list_response


class TestFormatAmount:
    def test_usd(self):
        assert format_amount(1000, "usd") == "10.00 USD"

    def test_usd_cents(self):
        assert format_amount(1, "usd") == "0.01 USD"

    def test_zero(self):
        assert format_amount(0, "usd") == "0.00 USD"

    def test_jpy_zero_decimal(self):
        assert format_amount(1000, "jpy") == "1,000 JPY"

    def test_none(self):
        assert format_amount(None) == "N/A"

    def test_default_currency(self):
        assert format_amount(500) == "5.00 USD"


class TestFormatTimestamp:
    def test_valid(self):
        result = format_timestamp(1700000000)
        assert "2023" in result
        assert "UTC" in result

    def test_none(self):
        assert format_timestamp(None) == "N/A"


class TestBuildListParams:
    def test_defaults(self):
        params = build_list_params()
        assert params == {"limit": 20}

    def test_with_cursor(self):
        params = build_list_params(limit=10, starting_after="cus_abc")
        assert params["limit"] == 10
        assert params["starting_after"] == "cus_abc"

    def test_clamps_limit(self):
        assert build_list_params(limit=200)["limit"] == 100
        assert build_list_params(limit=0)["limit"] == 1

    def test_filters(self):
        params = build_list_params(email="test@example.com", status=None)
        assert params["email"] == "test@example.com"
        assert "status" not in params


class TestFormatListResponse:
    def test_basic(self):
        resp = format_list_response([{"id": "a"}], has_more=False)
        assert resp["count"] == 1
        assert resp["has_more"] is False
        assert "next_cursor" not in resp

    def test_has_more(self):
        resp = format_list_response([{"id": "a"}, {"id": "b"}], has_more=True)
        assert resp["next_cursor"] == "b"
        assert "hint" in resp

    def test_empty(self):
        resp = format_list_response([], has_more=False)
        assert resp["count"] == 0


class TestFormatResponse:
    def test_json(self):
        result = format_response({"key": "value"}, format=ResponseFormat.JSON)
        assert '"key"' in result
        assert '"value"' in result

    def test_markdown(self):
        result = format_response({"name": "Test"}, format=ResponseFormat.MARKDOWN, title="My Title")
        assert "My Title" in result
        assert "Test" in result
