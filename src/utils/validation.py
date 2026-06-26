"""Validation utilities for common data validation tasks."""

import re
from typing import Any, Optional

from src.utils.type_guards import require_type


class Validator:
    """Collection of validation utilities."""

    EMAIL_PATTERN = re.compile(
        r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )
    URL_PATTERN = re.compile(
        r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?$"
    )
    PHONE_PATTERN = re.compile(r"^\+?1?\d{9,15}$")

    @staticmethod
    def _is_str(value: Any) -> bool:
        """Check if value is a string, returning False otherwise."""
        return isinstance(value, str)

    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Validate an email address format."""
        if not Validator._is_str(email):
            return False
        return bool(Validator.EMAIL_PATTERN.match(email))

    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Validate a URL format."""
        if not Validator._is_str(url):
            return False
        return bool(Validator.URL_PATTERN.match(url))

    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """Validate a phone number format."""
        if not Validator._is_str(phone):
            return False
        cleaned = phone.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
        return bool(Validator.PHONE_PATTERN.match(cleaned))

    @staticmethod
    def is_strong_password(password: str, min_length: int = 8) -> bool:
        """Check if a password meets strength requirements."""
        if not Validator._is_str(password):
            return False
        if len(password) < min_length:
            return False
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
        return all([has_upper, has_lower, has_digit, has_special])

    @staticmethod
    def is_valid_username(username: str, min_length: int = 3, max_length: int = 20) -> bool:
        """Validate a username (alphanumeric and underscores only)."""
        if not Validator._is_str(username):
            return False
        if not (min_length <= len(username) <= max_length):
            return False
        return bool(re.match(r"^[a-zA-Z0-9_]+$", username))

    @staticmethod
    def is_valid_ip(ip: str) -> bool:
        """Validate an IPv4 address."""
        if not Validator._is_str(ip):
            return False
        parts = ip.split(".")
        if len(parts) != 4:
            return False
        for part in parts:
            try:
                num = int(part)
                if num < 0 or num > 255:
                    return False
                if part != str(num):
                    return False
            except ValueError:
                return False
        return True

    @staticmethod
    def is_in_range(value: Any, min_val: Any, max_val: Any) -> bool:
        """Check if a value is within a specified range (inclusive)."""
        try:
            return min_val <= value <= max_val
        except TypeError:
            return False

    @staticmethod
    def is_non_empty_string(value: Any) -> bool:
        """Check if a value is a non-empty string."""
        return isinstance(value, str) and len(value.strip()) > 0

    @staticmethod
    def sanitize_input(text: str, max_length: Optional[int] = None) -> str:
        """Sanitize user input by stripping whitespace and optionally truncating."""
        require_type(text, str)
        result = text.strip()
        if max_length is not None and len(result) > max_length:
            result = result[:max_length]
        return result
