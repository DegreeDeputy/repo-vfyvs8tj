"""Inventory service for managing product operations."""

from typing import Dict, List, Optional, Tuple

from src.models.product import Product


class InventoryService:
    """Service layer for inventory management operations."""

    def __init__(self):
        self._products: Dict[str, Product] = {}

    @property
    def count(self) -> int:
        """Get the total number of products."""
        return len(self._products)

    @property
    def total_inventory_value(self) -> float:
        """Calculate the total value of all inventory."""
        return sum(p.total_value for p in self._products.values())

    def add_product(self, name: str, price: float, sku: str, **kwargs) -> Product:
        """Add a new product to inventory."""
        if sku in self._products:
            raise ValueError(f"Product with SKU '{sku}' already exists")
        product = Product(name=name, price=price, sku=sku, **kwargs)
        self._products[sku] = product
        return product

    def get_product(self, sku: str) -> Optional[Product]:
        """Get a product by SKU."""
        return self._products.get(sku)

    def get_all_products(self) -> List[Product]:
        """Get all products."""
        return list(self._products.values())

    def remove_product(self, sku: str) -> bool:
        """Remove a product from inventory."""
        if sku in self._products:
            del self._products[sku]
            return True
        return False

    def search_products(self, query: str) -> List[Product]:
        """Search products by name or description."""
        query_lower = query.lower()
        return [
            product
            for product in self._products.values()
            if query_lower in product.name.lower()
            or query_lower in product.description.lower()
        ]

    def get_products_by_category(self, category: str) -> List[Product]:
        """Get all products in a specific category."""
        return [
            product
            for product in self._products.values()
            if product.category.lower() == category.lower()
        ]

    def get_in_stock_products(self) -> List[Product]:
        """Get all products that are in stock."""
        return [
            product for product in self._products.values() if product.is_in_stock
        ]

    def get_out_of_stock_products(self) -> List[Product]:
        """Get all products that are out of stock."""
        return [
            product
            for product in self._products.values()
            if not product.is_in_stock
        ]

    def restock_product(self, sku: str, amount: int) -> Optional[int]:
        """Restock a product."""
        product = self._products.get(sku)
        if product is None:
            return None
        return product.restock(amount)

    def sell_product(self, sku: str, amount: int) -> Optional[int]:
        """Sell a quantity of a product."""
        product = self._products.get(sku)
        if product is None:
            return None
        return product.sell(amount)

    def apply_category_discount(self, category: str, percentage: float) -> List[Tuple[str, float]]:
        """Apply a discount to all products in a category."""
        results = []
        for product in self.get_products_by_category(category):
            new_price = product.apply_discount(percentage)
            results.append((product.sku, new_price))
        return results

    def get_low_stock_products(self, threshold: int = 5) -> List[Product]:
        """Get products with stock below a threshold."""
        return [
            product
            for product in self._products.values()
            if product.quantity <= threshold and product.is_available
        ]

    def get_products_by_tag(self, tag: str) -> List[Product]:
        """Get all products with a specific tag."""
        return [
            product
            for product in self._products.values()
            if tag in product.tags
        ]

    def get_price_range(self, min_price: float, max_price: float) -> List[Product]:
        """Get products within a price range."""
        if min_price > max_price:
            raise ValueError("min_price must be less than or equal to max_price")
        return [
            product
            for product in self._products.values()
            if min_price <= product.price <= max_price
        ]
