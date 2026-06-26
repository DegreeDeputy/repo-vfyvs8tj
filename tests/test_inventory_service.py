"""Tests for the InventoryService."""

import pytest

from src.services.inventory_service import InventoryService


@pytest.fixture
def service():
    """Create a fresh InventoryService for each test."""
    return InventoryService()


@pytest.fixture
def stocked_service():
    """Create an InventoryService with products."""
    svc = InventoryService()
    svc.add_product("Laptop", 999.99, "LAP-001", quantity=10, category="Electronics", tags=["featured"])
    svc.add_product("Mouse", 29.99, "MOU-001", quantity=50, category="Electronics", tags=["popular"])
    svc.add_product("Desk", 299.99, "DSK-001", quantity=3, category="Furniture", tags=["new"])
    svc.add_product("Chair", 199.99, "CHR-001", quantity=0, category="Furniture")
    return svc


class TestAddProduct:
    def test_add_basic_product(self, service):
        product = service.add_product("Widget", 9.99, "WDG-001")
        assert product.name == "Widget"
        assert product.price == 9.99
        assert product.sku == "WDG-001"

    def test_add_product_with_kwargs(self, service):
        product = service.add_product(
            "Gadget", 19.99, "GDG-001", quantity=25, category="Tech"
        )
        assert product.quantity == 25
        assert product.category == "Tech"

    def test_add_duplicate_sku_raises(self, service):
        service.add_product("Widget", 9.99, "WDG-001")
        with pytest.raises(ValueError, match="already exists"):
            service.add_product("Other", 5.99, "WDG-001")

    def test_count_increments(self, service):
        assert service.count == 0
        service.add_product("A", 1.0, "A-001")
        assert service.count == 1
        service.add_product("B", 2.0, "B-001")
        assert service.count == 2


class TestGetProduct:
    def test_get_existing_product(self, stocked_service):
        product = stocked_service.get_product("LAP-001")
        assert product is not None
        assert product.name == "Laptop"

    def test_get_nonexistent_product(self, stocked_service):
        assert stocked_service.get_product("NONE-001") is None

    def test_get_all_products(self, stocked_service):
        products = stocked_service.get_all_products()
        assert len(products) == 4


class TestRemoveProduct:
    def test_remove_existing(self, stocked_service):
        assert stocked_service.remove_product("LAP-001") is True
        assert stocked_service.get_product("LAP-001") is None
        assert stocked_service.count == 3

    def test_remove_nonexistent(self, stocked_service):
        assert stocked_service.remove_product("NONE-001") is False


class TestSearchProducts:
    def test_search_by_name(self, stocked_service):
        results = stocked_service.search_products("laptop")
        assert len(results) == 1
        assert results[0].sku == "LAP-001"

    def test_search_no_results(self, stocked_service):
        results = stocked_service.search_products("nonexistent")
        assert len(results) == 0

    def test_search_case_insensitive(self, stocked_service):
        results = stocked_service.search_products("MOUSE")
        assert len(results) == 1


class TestCategoryOperations:
    def test_get_products_by_category(self, stocked_service):
        electronics = stocked_service.get_products_by_category("Electronics")
        assert len(electronics) == 2

    def test_get_products_by_category_case_insensitive(self, stocked_service):
        furniture = stocked_service.get_products_by_category("furniture")
        assert len(furniture) == 2

    def test_get_products_by_nonexistent_category(self, stocked_service):
        results = stocked_service.get_products_by_category("Food")
        assert len(results) == 0

    def test_apply_category_discount(self, stocked_service):
        results = stocked_service.apply_category_discount("Electronics", 10)
        assert len(results) == 2
        laptop = stocked_service.get_product("LAP-001")
        assert laptop.price == pytest.approx(899.99, rel=1e-2)


class TestStockOperations:
    def test_get_in_stock_products(self, stocked_service):
        in_stock = stocked_service.get_in_stock_products()
        assert len(in_stock) == 3
        skus = [p.sku for p in in_stock]
        assert "CHR-001" not in skus

    def test_get_out_of_stock_products(self, stocked_service):
        out_of_stock = stocked_service.get_out_of_stock_products()
        assert len(out_of_stock) == 1
        assert out_of_stock[0].sku == "CHR-001"

    def test_restock_product(self, stocked_service):
        result = stocked_service.restock_product("CHR-001", 20)
        assert result == 20
        product = stocked_service.get_product("CHR-001")
        assert product.quantity == 20

    def test_restock_nonexistent(self, stocked_service):
        assert stocked_service.restock_product("NONE-001", 10) is None

    def test_sell_product(self, stocked_service):
        result = stocked_service.sell_product("MOU-001", 5)
        assert result == 45

    def test_sell_nonexistent(self, stocked_service):
        assert stocked_service.sell_product("NONE-001", 1) is None

    def test_get_low_stock_products(self, stocked_service):
        low_stock = stocked_service.get_low_stock_products(threshold=5)
        assert len(low_stock) == 2
        skus = [p.sku for p in low_stock]
        assert "DSK-001" in skus
        assert "CHR-001" in skus


class TestInventoryValue:
    def test_total_inventory_value(self, stocked_service):
        expected = (999.99 * 10) + (29.99 * 50) + (299.99 * 3) + (199.99 * 0)
        assert stocked_service.total_inventory_value == pytest.approx(expected)

    def test_total_inventory_value_empty(self, service):
        assert service.total_inventory_value == 0.0


class TestProductFiltering:
    def test_get_products_by_tag(self, stocked_service):
        featured = stocked_service.get_products_by_tag("featured")
        assert len(featured) == 1
        assert featured[0].sku == "LAP-001"

    def test_get_products_by_nonexistent_tag(self, stocked_service):
        results = stocked_service.get_products_by_tag("clearance")
        assert len(results) == 0

    def test_get_price_range(self, stocked_service):
        results = stocked_service.get_price_range(20.0, 300.0)
        assert len(results) == 3
        skus = [p.sku for p in results]
        assert "LAP-001" not in skus

    def test_get_price_range_invalid_raises(self, stocked_service):
        with pytest.raises(ValueError, match="min_price must be less than"):
            stocked_service.get_price_range(100.0, 10.0)
