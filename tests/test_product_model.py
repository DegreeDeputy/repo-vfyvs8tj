"""Tests for the Product model."""

import pytest
from datetime import datetime

from src.models.product import Product


class TestProductCreation:
    def test_create_basic_product(self):
        product = Product(name="Widget", price=9.99, sku="WDG-001")
        assert product.name == "Widget"
        assert product.price == 9.99
        assert product.sku == "WDG-001"
        assert product.quantity == 0
        assert product.is_available is True

    def test_create_product_with_all_fields(self):
        product = Product(
            name="Gadget",
            price=29.99,
            sku="GDG-001",
            description="A fancy gadget",
            quantity=50,
            category="Electronics",
            tags=["new", "featured"],
            metadata={"color": "blue"},
        )
        assert product.description == "A fancy gadget"
        assert product.quantity == 50
        assert product.category == "Electronics"
        assert product.tags == ["new", "featured"]
        assert product.metadata == {"color": "blue"}

    def test_create_product_negative_price_raises(self):
        with pytest.raises(ValueError, match="Price cannot be negative"):
            Product(name="Bad", price=-1.0, sku="BAD-001")

    def test_create_product_negative_quantity_raises(self):
        with pytest.raises(ValueError, match="Quantity cannot be negative"):
            Product(name="Bad", price=1.0, sku="BAD-001", quantity=-1)

    def test_create_product_empty_name_raises(self):
        with pytest.raises(ValueError, match="Product name cannot be empty"):
            Product(name="", price=1.0, sku="BAD-001")

    def test_create_product_empty_sku_raises(self):
        with pytest.raises(ValueError, match="Product SKU cannot be empty"):
            Product(name="Test", price=1.0, sku="")

    def test_created_at_default(self):
        product = Product(name="Test", price=1.0, sku="TST-001")
        assert isinstance(product.created_at, datetime)


class TestProductProperties:
    def test_is_in_stock_true(self):
        product = Product(name="Widget", price=9.99, sku="W-001", quantity=10)
        assert product.is_in_stock is True

    def test_is_in_stock_false_no_quantity(self):
        product = Product(name="Widget", price=9.99, sku="W-001", quantity=0)
        assert product.is_in_stock is False

    def test_is_in_stock_false_not_available(self):
        product = Product(
            name="Widget", price=9.99, sku="W-001", quantity=10, is_available=False
        )
        assert product.is_in_stock is False

    def test_total_value(self):
        product = Product(name="Widget", price=10.0, sku="W-001", quantity=5)
        assert product.total_value == 50.0

    def test_total_value_zero_quantity(self):
        product = Product(name="Widget", price=10.0, sku="W-001", quantity=0)
        assert product.total_value == 0.0


class TestProductDiscount:
    def test_apply_discount(self):
        product = Product(name="Widget", price=100.0, sku="W-001")
        new_price = product.apply_discount(20)
        assert new_price == 80.0
        assert product.price == 80.0

    def test_apply_zero_discount(self):
        product = Product(name="Widget", price=50.0, sku="W-001")
        new_price = product.apply_discount(0)
        assert new_price == 50.0

    def test_apply_full_discount(self):
        product = Product(name="Widget", price=50.0, sku="W-001")
        new_price = product.apply_discount(100)
        assert new_price == 0.0

    def test_apply_invalid_discount_over_100(self):
        product = Product(name="Widget", price=50.0, sku="W-001")
        with pytest.raises(ValueError, match="between 0 and 100"):
            product.apply_discount(101)

    def test_apply_negative_discount(self):
        product = Product(name="Widget", price=50.0, sku="W-001")
        with pytest.raises(ValueError, match="between 0 and 100"):
            product.apply_discount(-10)


class TestProductStock:
    def test_restock(self):
        product = Product(name="Widget", price=10.0, sku="W-001", quantity=5)
        result = product.restock(10)
        assert result == 15
        assert product.quantity == 15

    def test_restock_negative_raises(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        with pytest.raises(ValueError, match="Restock amount cannot be negative"):
            product.restock(-1)

    def test_sell(self):
        product = Product(name="Widget", price=10.0, sku="W-001", quantity=10)
        result = product.sell(3)
        assert result == 7
        assert product.quantity == 7

    def test_sell_negative_raises(self):
        product = Product(name="Widget", price=10.0, sku="W-001", quantity=10)
        with pytest.raises(ValueError, match="Sell amount cannot be negative"):
            product.sell(-1)

    def test_sell_insufficient_stock_raises(self):
        product = Product(name="Widget", price=10.0, sku="W-001", quantity=5)
        with pytest.raises(ValueError, match="Insufficient stock"):
            product.sell(10)


class TestProductTags:
    def test_add_tag(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        product.add_tag("sale")
        assert "sale" in product.tags

    def test_add_duplicate_tag(self):
        product = Product(name="Widget", price=10.0, sku="W-001", tags=["sale"])
        product.add_tag("sale")
        assert product.tags.count("sale") == 1

    def test_add_empty_tag_raises(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        with pytest.raises(ValueError, match="Cannot add an empty string"):
            product.add_tag("")

    def test_remove_tag(self):
        product = Product(name="Widget", price=10.0, sku="W-001", tags=["sale", "new"])
        product.remove_tag("sale")
        assert "sale" not in product.tags
        assert "new" in product.tags

    def test_remove_nonexistent_tag(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        product.remove_tag("nonexistent")
        assert product.tags == []


class TestProductMetadata:
    def test_set_metadata(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        product.set_metadata("color", "red")
        assert product.metadata["color"] == "red"

    def test_set_metadata_empty_key_raises(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        with pytest.raises(ValueError, match="Metadata key cannot be empty"):
            product.set_metadata("", "value")

    def test_get_metadata_existing(self):
        product = Product(name="Widget", price=10.0, sku="W-001", metadata={"size": "L"})
        assert product.get_metadata("size") == "L"

    def test_get_metadata_missing_default(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        assert product.get_metadata("missing") is None

    def test_get_metadata_missing_custom_default(self):
        product = Product(name="Widget", price=10.0, sku="W-001")
        assert product.get_metadata("missing", "N/A") == "N/A"


class TestProductSerialization:
    def test_to_dict(self):
        product = Product(
            name="Widget",
            price=9.99,
            sku="W-001",
            description="A widget",
            quantity=10,
            category="Tools",
            tags=["popular"],
        )
        data = product.to_dict()
        assert data["name"] == "Widget"
        assert data["price"] == 9.99
        assert data["sku"] == "W-001"
        assert data["quantity"] == 10
        assert data["tags"] == ["popular"]

    def test_from_dict(self):
        data = {
            "name": "Gadget",
            "price": 19.99,
            "sku": "G-001",
            "description": "A gadget",
            "quantity": 5,
            "category": "Electronics",
            "tags": ["new"],
            "metadata": {"weight": "100g"},
            "created_at": "2024-06-01T10:00:00",
            "is_available": True,
        }
        product = Product.from_dict(data)
        assert product.name == "Gadget"
        assert product.price == 19.99
        assert product.quantity == 5
        assert product.tags == ["new"]

    def test_from_dict_minimal(self):
        data = {"name": "Test", "price": 1.0, "sku": "T-001"}
        product = Product.from_dict(data)
        assert product.name == "Test"
        assert product.quantity == 0
        assert product.tags == []

    def test_from_dict_without_created_at(self):
        data = {"name": "Test", "price": 1.0, "sku": "T-001"}
        product = Product.from_dict(data)
        assert isinstance(product.created_at, datetime)

    def test_roundtrip_serialization(self):
        original = Product(
            name="Roundtrip",
            price=42.0,
            sku="RT-001",
            quantity=7,
            tags=["test"],
            metadata={"key": "val"},
        )
        data = original.to_dict()
        restored = Product.from_dict(data)
        assert restored.name == original.name
        assert restored.price == original.price
        assert restored.sku == original.sku
        assert restored.quantity == original.quantity
