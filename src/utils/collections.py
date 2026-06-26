"""Collection utility functions for managing lists and sets."""

from typing import List, TypeVar

T = TypeVar("T")


def add_unique(items: List[T], item: T) -> None:
    """Add an item to a list only if it is non-falsy and not already present."""
    if item and item not in items:
        items.append(item)


def remove_if_present(items: List[T], item: T) -> None:
    """Remove an item from a list if it is present."""
    if item in items:
        items.remove(item)
