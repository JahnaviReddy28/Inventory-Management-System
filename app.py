
from flask import Flask, jsonify, request
import inventory

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Inventory Management System API is running"
    })


@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()

    try:
        product = inventory.add_product(
            data["product_id"],
            data["name"],
            float(data["price"]),
            int(data["quantity"])
        )
        return jsonify(product), 201

    except (ValueError, KeyError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@app.route("/products", methods=["GET"])
def view_products():
    return jsonify(inventory.view_products()), 200


@app.route("/products/<product_id>", methods=["PUT"])
def update_quantity(product_id):
    data = request.get_json()

    try:
        product = inventory.update_quantity(
            product_id,
            int(data["quantity"])
        )
        return jsonify(product), 200

    except (ValueError, KeyError, TypeError) as error:
        return jsonify({"error": str(error)}), 400


@app.route("/products/<product_id>", methods=["DELETE"])
def delete_product(product_id):
    try:
        inventory.delete_product(product_id)
        return jsonify({"message": "Product deleted"}), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 404


@app.route("/products/<product_id>/stock", methods=["GET"])
def check_stock(product_id):
    try:
        quantity = inventory.check_stock(product_id)
        return jsonify({
            "product_id": product_id,
            "available_stock": quantity
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 404


@app.route("/low-stock", methods=["GET"])
def low_stock():
    threshold = request.args.get("threshold", default=5, type=int)

    if threshold < 0:
        return jsonify({"error": "Threshold cannot be negative"}), 400

    return jsonify(inventory.low_stock_alert(threshold)), 200


if __name__ == "__main__":
    app.run(debug=True)
