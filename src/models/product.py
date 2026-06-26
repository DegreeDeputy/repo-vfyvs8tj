"""Product model for representing product entities."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional

from src.utils.collections import add_unique, remove_if_present
from src.utils.serialization import parse_datetime


@dataclass
class Product:
    """Represents a product in the inventory system."""

    name: str
    price: float
    sku: str
    description: str = ""
    quantity: int = 0
    category: str = ""
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, str] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    is_available: bool = True

    def __post_init__(self):
        """Validate product data after initialization."""
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative")
        if not self.name:
            raise ValueError("Product name cannot be empty")
        if not self.sku:
            raise ValueError("Product SKU cannot be empty")

    @property
    def is_in_stock(self) -> bool:
        """Check if the product is in stock."""
        return self.quantity > 0 and self.is_available

    @property
    def total_value(self) -> float:
        """Calculate the total inventory value for this product."""
        return self.price * self.quantity

    def apply_discount(self, percentage: float) -> float:
        """Apply a percentage discount and return the new price."""
        if not (0 <= percentage <= 100):
            raise ValueError("Discount percentage must be between 0 and 100")
        discount_amount = self.price * (percentage / 100)
        self.price = round(self.price - discount_amount, 2)
        return self.price

    def restock(self, amount: int) -> int:
        """Add stock to the product."""
        if amount < 0:
            raise ValueError("Restock amount cannot be negative")
        self.quantity += amount
        return self.quantity

    def sell(self, amount: int) -> int:
        """Sell a quantity of the product."""
        if amount < 0:
            raise ValueError("Sell amount cannot be negative")
        if amount > self.quantity:
            raise ValueError("Insufficient stock")
        self.quantity -= amount
        return self.quantity

    def add_tag(self, tag: str) -> None:
        """Add a tag to the product."""
        add_unique(self.tags, tag)

    def remove_tag(self, tag: str) -> None:
        """Remove a tag from the product."""
        remove_if_present(self.tags, tag)

    def set_metadata(self, key: str, value: str) -> None:
        """Set a metadata key-value pair."""
        if not key:
            raise ValueError("Metadata key cannot be empty")
        self.metadata[key] = value

    def get_metadata(self, key: str, default: Optional[str] = None) -> Optional[str]:
        """Get a metadata value by key."""
        return self.metadata.get(key, default)

    def to_dict(self) -> dict:
        """Serialize the product to a dictionary."""
        return {
            "name": self.name,
            "price": self.price,
            "sku": self.sku,
            "description": self.description,
            "quantity": self.quantity,
            "category": self.category,
            "tags": self.tags,
            "metadata": self.metadata,
            "created_at": self.created_at.isoformat(),
            "is_available": self.is_available,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        """Create a Product from a dictionary.

        Raises:
            KeyError: If required keys ('name', 'price', 'sku') are missing.
        """
        missing = [k for k in ("name", "price", "sku") if k not in data]
        if missing:
            raise KeyError(
                f"Missing required key(s) for Product: {', '.join(missing)}"
            )
        return cls(
            name=data["name"],
            price=data["price"],
            sku=data["sku"],
            description=data.get("description", ""),
            quantity=data.get("quantity", 0),
            category=data.get("category", ""),
            tags=data.get("tags", []),
            metadata=data.get("metadata", {}),
            created_at=parse_datetime(data.get("created_at")),
            is_available=data.get("is_available", True),
        )
