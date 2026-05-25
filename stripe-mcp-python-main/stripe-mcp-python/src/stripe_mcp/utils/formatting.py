"""Response formatting — JSON and Markdown output for all tools."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from enum import Enum
from typing import Any


class ResponseFormat(str, Enum):
    """Output format for tool responses."""
    MARKDOWN = "markdown"
    JSON = "json"


def format_response(
    data: dict[str, Any] | list[dict[str, Any]],
    format: ResponseFormat = ResponseFormat.JSON,
    title: str | None = None,
) -> str:
    """Format response in the requested format."""
    if format == ResponseFormat.JSON:
        return json.dumps(data, indent=2, default=_json_serializer)
    return _to_markdown(data, title)


def format_timestamp(ts: int | float | None) -> str:
    """Convert Unix timestamp to human-readable string."""
    if ts is None:
        return "N/A"
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def format_amount(amount: int | None, currency: str | None = None) -> str:
    """Format Stripe amount (cents) to readable string like '$12.50 USD'."""
    if amount is None:
        return "N/A"

    zero_decimal = {"bif", "clp", "djf", "gnf", "jpy", "kmf", "krw", "mga",
                    "pyg", "rwf", "ugx", "vnd", "vuv", "xaf", "xof", "xpf"}
    cur = (currency or "usd").lower()
    formatted = f"{amount:,}" if cur in zero_decimal else f"{amount / 100:,.2f}"
    return f"{formatted} {cur.upper()}"


def _json_serializer(obj: Any) -> Any:
    if isinstance(obj, datetime):
        return obj.isoformat()
    if isinstance(obj, Enum):
        return obj.value
    return str(obj)


def _to_markdown(data: dict[str, Any] | list[dict[str, Any]], title: str | None = None) -> str:
    lines: list[str] = []
    if title:
        lines.append(f"## {title}\n")

    if isinstance(data, list):
        for i, item in enumerate(data, 1):
            lines.append(f"### {i}. {item.get('id', 'Item')}")
            lines.extend(_dict_to_md(item))
            lines.append("")
    elif isinstance(data, dict):
        if "items" in data and isinstance(data["items"], list):
            if data.get("count") is not None:
                lines.append(f"**Showing {data['count']} results**")
                if data.get("has_more"):
                    lines.append("*(More results available)*\n")
            for i, item in enumerate(data["items"], 1):
                lines.append(f"### {i}. {item.get('id', 'Item')}")
                lines.extend(_dict_to_md(item))
                lines.append("")
            if data.get("hint"):
                lines.append(f"> {data['hint']}")
        else:
            lines.extend(_dict_to_md(data))

    return "\n".join(lines)


_TIMESTAMP_KEYS = {"created", "current_period_start", "current_period_end",
                   "trial_start", "trial_end", "canceled_at"}
_AMOUNT_KEYS = {"amount", "unit_amount", "amount_off", "amount_due", "amount_paid",
                "amount_remaining", "total"}


def _dict_to_md(d: dict[str, Any], indent: int = 0) -> list[str]:
    lines: list[str] = []
    prefix = "  " * indent
    for key, value in d.items():
        if value is None or key.startswith("_"):
            continue
        label = key.replace("_", " ").title()
        if isinstance(value, dict):
            lines.append(f"{prefix}- **{label}**:")
            lines.extend(_dict_to_md(value, indent + 1))
        elif isinstance(value, list):
            if not value:
                continue
            lines.append(f"{prefix}- **{label}**: {', '.join(str(v) for v in value[:5])}")
            if len(value) > 5:
                lines.append(f"{prefix}  *(and {len(value) - 5} more)*")
        elif key in _TIMESTAMP_KEYS:
            lines.append(f"{prefix}- **{label}**: {format_timestamp(value)}")
        elif key in _AMOUNT_KEYS or key.endswith("_amount"):
            lines.append(f"{prefix}- **{label}**: {format_amount(value)}")
        else:
            lines.append(f"{prefix}- **{label}**: {value}")
    return lines
