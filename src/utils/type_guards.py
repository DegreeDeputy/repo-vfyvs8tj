"""Type guard decorators and utilities for input validation."""

import functools
from typing import Any, Type


def require_type(value: Any, expected_type: Type, param_name: str = "Input") -> None:
    """Raise TypeError if value is not of the expected type."""
    if not isinstance(value, expected_type):
        raise TypeError(f"{param_name} must be a {expected_type.__name__}")


def ensure_str(func):
    """Decorator that validates the first positional argument is a string."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # For static methods, args[0] is the first real argument.
        # For regular methods, args[0] is self and args[1] is the first argument.
        # Since these are all @staticmethod, the first arg is the value.
        if not args:
            raise TypeError("Input must be a string")
        text = args[0]
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return func(*args, **kwargs)

    return wrapper
