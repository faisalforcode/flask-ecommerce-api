from flask import Blueprint, jsonify, request
from extensions import db
from models.cart import CartItem
from models.product import Product

cart_bp = Blueprint("cart", __name__)

@cart_bp.route("/<session_id>", methods=["GET"])
def get_cart(session_id):
    items = CartItem.query.filter_by(session_id=session_id).all()
    total = sum(i.quantity * i.product.price for i in items)
    return jsonify({"items": [i.to_dict() for i in items], "total": total})

@cart_bp.route("/<session_id>", methods=["POST"])
def add_to_cart(session_id):
    data = request.get_json()
    product = Product.query.get_or_404(data["product_id"])
    item = CartItem.query.filter_by(session_id=session_id, product_id=product.id).first()
    if item:
        item.quantity += data.get("quantity", 1)
    else:
        item = CartItem(session_id=session_id, product_id=product.id, quantity=data.get("quantity", 1))
        db.session.add(item)
    db.session.commit()
    return jsonify(item.to_dict()), 201

@cart_bp.route("/<session_id>/<int:item_id>", methods=["DELETE"])
def remove_from_cart(session_id, item_id):
    item = CartItem.query.filter_by(id=item_id, session_id=session_id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    return jsonify({"message": "Item removed"})

@cart_bp.route("/<session_id>", methods=["DELETE"])
def clear_cart(session_id):
    CartItem.query.filter_by(session_id=session_id).delete()
    db.session.commit()
    return jsonify({"message": "Cart cleared"})
