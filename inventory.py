
import json
import os

DATA_FILE = "products.json"


def load_products():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_products(products):
    with open(DATA_FILE, "w") as file:
        json.dump(products, file, indent=4)


def add_product(product_id, name, price, quantity):
    products = load_products()

    if any(p["product_id"] == product_id for p in products):
        raise ValueError("Product already exists")

    if price <= 0:
        raise ValueError("Price must be greater than zero")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    product = {
        "product_id": product_id,
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)
    save_products(products)

    return product


def view_products():
    return load_products()


def update_quantity(product_id, quantity):
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    products = load_products()

    for product in products:
        if product["product_id"] == product_id:
            product["quantity"] = quantity
            save_products(products)
            return product

    raise ValueError("Product not found")


def delete_product(product_id):
    products = load_products()

    updated_products = [
        p for p in products
        if p["product_id"] != product_id
    ]

    if len(products) == len(updated_products):
        raise ValueError("Product not found")

    save_products(updated_products)
    return True


def check_stock(product_id):
    products = load_products()

    for product in products:
        if product["product_id"] == product_id:
            return product["quantity"]

    raise ValueError("Product not found")


def low_stock_alert(threshold=5):
    products = load_products()

    return [
        p for p in products
        if p["quantity"] <= threshold
    ]
