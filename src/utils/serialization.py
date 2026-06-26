"""Serialization utilities for common data conversion tasks."""

from datetime import datetime
from typing import Optional


def parse_datetime(value: Optional[str]) -> datetime:
    """Parse an ISO-format datetime string, returning now() if value is None.

    Raises:
        TypeError: If value is not a string or None.
        ValueError: If the string is not a valid ISO-format datetime.
    """
    if value is None:
        return datetime.now()
    if not isinstance(value, str):
        raise TypeError(
            f"Expected a string or None for datetime parsing, got {type(value).__name__}"
        )
    return datetime.fromisoformat(value)
