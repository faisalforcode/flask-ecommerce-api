from flask import Blueprint, jsonify, request
from extensions import db
from models.order import Order, OrderItem
from models.product import Product

orders_bp = Blueprint("orders", __name__)

@orders_bp.route("/", methods=["GET"])
def list_orders():
    return jsonify([o.to_dict() for o in Order.query.all()])

@orders_bp.route("/<int:order_id>", methods=["GET"])
def get_order(order_id):
    order = Order.query.get_or_404(order_id)
    return jsonify(order.to_dict())

@orders_bp.route("/", methods=["POST"])
def create_order():
    data = request.get_json()
    order = Order()
    db.session.add(order)

    for item in data.get("items", []):
        product = Product.query.get_or_404(item["product_id"])
        if product.stock < item["quantity"]:
            return jsonify({"error": f"Insufficient stock for {product.name}"}), 400
        product.stock -= item["quantity"]
        order_item = OrderItem(
            order=order,
            product_id=product.id,
            quantity=item["quantity"],
            unit_price=product.price,
        )
        db.session.add(order_item)

    db.session.commit()
    return jsonify(order.to_dict()), 201

@orders_bp.route("/<int:order_id>/status", methods=["PATCH"])
def update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    data = request.get_json()
    order.status = data.get("status", order.status)
    db.session.commit()
    return jsonify(order.to_dict())
