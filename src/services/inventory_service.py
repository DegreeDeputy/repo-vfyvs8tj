"""Inventory service for managing product operations."""

from typing import List, Optional, Tuple

from src.models.product import Product
from src.services.base_service import BaseService


class InventoryService(BaseService[Product]):
    """Service layer for inventory management operations."""

    def __init__(self):
        super().__init__()

    @property
    def count(self) -> int:
        """Get the total number of products."""
        return super().count

    @property
    def total_inventory_value(self) -> float:
        """Calculate the total value of all inventory."""
        return sum(p.total_value for p in self._items.values())

    def add_product(self, name: str, price: float, sku: str, **kwargs) -> Product:
        """Add a new product to inventory."""
        product = Product(name=name, price=price, sku=sku, **kwargs)
        return self._add(sku, product, entity_name=f"Product with SKU")

    def get_product(self, sku: str) -> Optional[Product]:
        """Get a product by SKU."""
        return self._get(sku)

    def get_all_products(self) -> List[Product]:
        """Get all products."""
        return self._get_all()

    def remove_product(self, sku: str) -> bool:
        """Remove a product from inventory."""
        return self._delete(sku)

    def search_products(self, query: str) -> List[Product]:
        """Search products by name or description."""
        return self._search(
            query,
            lambda p: p.name,
            lambda p: p.description,
        )

    def get_products_by_category(self, category: str) -> List[Product]:
        """Get all products in a specific category."""
        return self._filter(
            lambda p: p.category.lower() == category.lower()
        )

    def get_in_stock_products(self) -> List[Product]:
        """Get all products that are in stock."""
        return self._filter(lambda p: p.is_in_stock)

    def get_out_of_stock_products(self) -> List[Product]:
        """Get all products that are out of stock."""
        return self._filter(lambda p: not p.is_in_stock)

    def restock_product(self, sku: str, amount: int) -> Optional[int]:
        """Restock a product."""
        return self._lookup_and_apply(sku, lambda p: p.restock(amount))

    def sell_product(self, sku: str, amount: int) -> Optional[int]:
        """Sell a quantity of a product."""
        return self._lookup_and_apply(sku, lambda p: p.sell(amount))

    def apply_category_discount(self, category: str, percentage: float) -> List[Tuple[str, float]]:
        """Apply a discount to all products in a category."""
        results = []
        for product in self.get_products_by_category(category):
            new_price = product.apply_discount(percentage)
            results.append((product.sku, new_price))
        return results

    def get_low_stock_products(self, threshold: int = 5) -> List[Product]:
        """Get products with stock below a threshold."""
        return self._filter(
            lambda p: p.quantity <= threshold and p.is_available
        )

    def get_products_by_tag(self, tag: str) -> List[Product]:
        """Get all products with a specific tag."""
        return self._filter(lambda p: tag in p.tags)

    def get_price_range(self, min_price: float, max_price: float) -> List[Product]:
        """Get products within a price range."""
        if min_price > max_price:
            raise ValueError("min_price must be less than or equal to max_price")
        return self._filter(
            lambda p: min_price <= p.price <= max_price
        )
