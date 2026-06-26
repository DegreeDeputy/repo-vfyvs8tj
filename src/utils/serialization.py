"""Serialization utilities for common data conversion tasks."""

from datetime import datetime
from typing import Optional


def parse_datetime(value: Optional[str]) -> datetime:
    """Parse an ISO-format datetime string, returning now() if value is None or empty."""
    if isinstance(value, str):
        return datetime.fromisoformat(value)
    return datetime.now()
