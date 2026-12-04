
import pytest
import inventory


@pytest.fixture(autouse=True)
def setup_inventory(tmp_path, monkeypatch):
    test_file = tmp_path / "test_products.json"
    monkeypatch.setattr(inventory, "DATA_FILE", str(test_file))


def test_add_product():
    product = inventory.add_product(
        "101", "Laptop", 50000, 10
    )

    assert product["name"] == "Laptop"
    assert product["price"] == 50000
    assert product["quantity"] == 10


def test_view_products():
    inventory.add_product("102", "Mouse", 500, 20)

    products = inventory.view_products()

    assert len(products) == 1
    assert products[0]["product_id"] == "102"


def test_update_quantity():
    inventory.add_product("103", "Keyboard", 1000, 5)

    updated = inventory.update_quantity("103", 15)

    assert updated["quantity"] == 15


def test_delete_product():
    inventory.add_product("104", "Monitor", 12000, 8)

    result = inventory.delete_product("104")

    assert result is True
    assert inventory.view_products() == []


def test_check_stock():
    inventory.add_product("105", "Phone", 20000, 12)

    stock = inventory.check_stock("105")

    assert stock == 12


def test_low_stock_alert():
    inventory.add_product("106", "USB", 300, 2)
    inventory.add_product("107", "Laptop", 50000, 20)

    low_stock = inventory.low_stock_alert()

    assert len(low_stock) == 1
    assert low_stock[0]["product_id"] == "106"


def test_invalid_price():
    with pytest.raises(ValueError):
        inventory.add_product("108", "Tablet", 0, 5)


def test_invalid_quantity():
    with pytest.raises(ValueError):
        inventory.add_product("109", "Camera", 10000, -2)


def test_duplicate_product():
    inventory.add_product("110", "Speaker", 2000, 5)

    with pytest.raises(ValueError):
        inventory.add_product("110", "Speaker", 2000, 5)


def test_product_not_found():
    with pytest.raises(ValueError):
        inventory.check_stock("999")
