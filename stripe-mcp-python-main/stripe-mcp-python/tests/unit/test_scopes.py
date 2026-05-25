"""Tests for scope enforcement."""

from stripe_mcp.auth.scopes import check_scope


class TestCheckScope:
    def test_admin_has_all_access(self):
        assert check_scope("stripe_delete_customer", ["stripe:admin"]) is True
        assert check_scope("stripe_list_customers", ["stripe:admin"]) is True

    def test_read_scope(self):
        assert check_scope("stripe_list_customers", ["stripe:read"]) is True
        assert check_scope("stripe_get_customer", ["stripe:read"]) is True

    def test_read_cannot_write(self):
        assert check_scope("stripe_create_customer", ["stripe:read"]) is False

    def test_write_scope(self):
        assert check_scope("stripe_create_customer", ["stripe:write"]) is True
        assert check_scope("stripe_update_customer", ["stripe:write"]) is True

    def test_delete_scope(self):
        assert check_scope("stripe_delete_customer", ["stripe:delete"]) is True
        assert check_scope("stripe_void_invoice", ["stripe:delete"]) is True

    def test_unknown_tool_requires_admin(self):
        assert check_scope("unknown_tool", ["stripe:read"]) is False
        assert check_scope("unknown_tool", ["stripe:admin"]) is True
