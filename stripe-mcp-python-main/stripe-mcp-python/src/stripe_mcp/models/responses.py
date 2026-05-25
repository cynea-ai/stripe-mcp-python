"""Structured output models for type-safe responses."""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel


class StripeListResponse(BaseModel):
    """Standard list response with pagination."""
    count: int
    items: list[dict[str, Any]]
    has_more: bool
    total_count: Optional[int] = None
    next_cursor: Optional[str] = None
    hint: Optional[str] = None


class StripeActionResponse(BaseModel):
    """Standard action response (create/update/delete)."""
    success: bool
    data: dict[str, Any]
    message: Optional[str] = None


class StripeErrorResponse(BaseModel):
    """Standard error response."""
    error: bool = True
    type: str
    message: str
    suggestion: Optional[str] = None
    param: Optional[str] = None
