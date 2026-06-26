"""Collection utility functions for managing lists and sets."""

from typing import List, TypeVar

T = TypeVar("T")


def add_unique(items: List[T], item: T) -> None:
    """Add an item to a list only if it is not already present.

    Raises:
        ValueError: If item is None or an empty string.
    """
    if item is None:
        raise ValueError("Cannot add None to the collection")
    if isinstance(item, str) and item == "":
        raise ValueError("Cannot add an empty string to the collection")
    if item not in items:
        items.append(item)


def remove_if_present(items: List[T], item: T) -> None:
    """Remove an item from a list if it is present."""
    if item in items:
        items.remove(item)
