"""Base service providing common CRUD operations over an in-memory dictionary store."""

from typing import Callable, Dict, Generic, List, Optional, TypeVar

T = TypeVar("T")


class BaseService(Generic[T]):
    """Generic base class for dictionary-backed service layers.

    Subclasses store items in self._items keyed by a string identifier.
    """

    def __init__(self):
        self._items: Dict[str, T] = {}

    @property
    def count(self) -> int:
        """Get the total number of items."""
        return len(self._items)

    def _add(self, key: str, item: T, entity_name: str = "Item") -> T:
        """Add an item, raising ValueError if the key already exists."""
        if key in self._items:
            raise ValueError(f"{entity_name} '{key}' already exists")
        self._items[key] = item
        return item

    def _get(self, key: str) -> Optional[T]:
        """Get an item by key, or None if not found."""
        return self._items.get(key)

    def _get_all(self) -> List[T]:
        """Get all items."""
        return list(self._items.values())

    def _delete(self, key: str) -> bool:
        """Delete an item by key. Returns True if deleted, False if not found."""
        if key in self._items:
            del self._items[key]
            return True
        return False

    def _filter(self, predicate: Callable[[T], bool]) -> List[T]:
        """Return all items matching the predicate."""
        return [item for item in self._items.values() if predicate(item)]

    def _search(self, query: str, *field_getters: Callable[[T], str]) -> List[T]:
        """Search items by checking query (case-insensitive) against field values."""
        query_lower = query.lower()
        return [
            item
            for item in self._items.values()
            if any(query_lower in getter(item).lower() for getter in field_getters)
        ]

    def _lookup_and_act(self, key: str, action: Callable[[T], None]) -> bool:
        """Look up an item by key and perform an action. Returns False if not found."""
        item = self._items.get(key)
        if item is None:
            return False
        action(item)
        return True

    def _lookup_and_apply(self, key: str, action: Callable[[T], any]) -> Optional[any]:
        """Look up an item by key and return the result of action. Returns None if not found."""
        item = self._items.get(key)
        if item is None:
            return None
        return action(item)
