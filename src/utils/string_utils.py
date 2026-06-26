"""String utility functions for text processing and manipulation."""


class StringUtils:
    """Collection of string manipulation utilities."""

    @staticmethod
    def reverse(text: str) -> str:
        """Reverse a string."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return text[::-1]

    @staticmethod
    def is_palindrome(text: str) -> bool:
        """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        cleaned = text.lower().replace(" ", "")
        return cleaned == cleaned[::-1]

    @staticmethod
    def truncate(text: str, max_length: int, suffix: str = "...") -> str:
        """Truncate a string to a maximum length with an optional suffix."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        if max_length < 0:
            raise ValueError("max_length must be non-negative")
        if len(text) <= max_length:
            return text
        if max_length <= len(suffix):
            return text[:max_length]
        return text[: max_length - len(suffix)] + suffix

    @staticmethod
    def capitalize_words(text: str) -> str:
        """Capitalize the first letter of each word."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return " ".join(word.capitalize() for word in text.split())

    @staticmethod
    def count_vowels(text: str) -> int:
        """Count the number of vowels in a string."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return sum(1 for char in text.lower() if char in "aeiou")

    @staticmethod
    def snake_to_camel(text: str) -> str:
        """Convert snake_case to camelCase."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        components = text.split("_")
        if not components:
            return ""
        return components[0] + "".join(x.title() for x in components[1:])

    @staticmethod
    def camel_to_snake(text: str) -> str:
        """Convert camelCase to snake_case."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        result = []
        for i, char in enumerate(text):
            if char.isupper() and i > 0:
                result.append("_")
            result.append(char.lower())
        return "".join(result)

    @staticmethod
    def remove_duplicates(text: str) -> str:
        """Remove consecutive duplicate characters."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        if not text:
            return ""
        result = [text[0]]
        for char in text[1:]:
            if char != result[-1]:
                result.append(char)
        return "".join(result)
