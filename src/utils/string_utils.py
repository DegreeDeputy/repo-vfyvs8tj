"""String utility functions for text processing and manipulation."""

from src.utils.type_guards import ensure_str


class StringUtils:
    """Collection of string manipulation utilities."""

    @staticmethod
    @ensure_str
    def reverse(text: str) -> str:
        """Reverse a string."""
        return text[::-1]

    @staticmethod
    @ensure_str
    def is_palindrome(text: str) -> bool:
        """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
        cleaned = text.lower().replace(" ", "")
        return cleaned == cleaned[::-1]

    @staticmethod
    @ensure_str
    def truncate(text: str, max_length: int, suffix: str = "...") -> str:
        """Truncate a string to a maximum length with an optional suffix."""
        if max_length < 0:
            raise ValueError("max_length must be non-negative")
        if len(text) <= max_length:
            return text
        if max_length <= len(suffix):
            return text[:max_length]
        return text[: max_length - len(suffix)] + suffix

    @staticmethod
    @ensure_str
    def capitalize_words(text: str) -> str:
        """Capitalize the first letter of each word."""
        return " ".join(word.capitalize() for word in text.split())

    @staticmethod
    @ensure_str
    def count_vowels(text: str) -> int:
        """Count the number of vowels in a string."""
        return sum(1 for char in text.lower() if char in "aeiou")

    @staticmethod
    @ensure_str
    def snake_to_camel(text: str) -> str:
        """Convert snake_case to camelCase."""
        components = text.split("_")
        if not components:
            return ""
        return components[0] + "".join(x.title() for x in components[1:])

    @staticmethod
    @ensure_str
    def camel_to_snake(text: str) -> str:
        """Convert camelCase to snake_case."""
        result = []
        for i, char in enumerate(text):
            if char.isupper() and i > 0:
                result.append("_")
            result.append(char.lower())
        return "".join(result)

    @staticmethod
    @ensure_str
    def remove_duplicates(text: str) -> str:
        """Remove consecutive duplicate characters."""
        if not text:
            return ""
        result = [text[0]]
        for char in text[1:]:
            if char != result[-1]:
                result.append(char)
        return "".join(result)
