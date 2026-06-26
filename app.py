from flask import Flask
from extensions import db
from routes.products import products_bp
from routes.orders import orders_bp
from routes.cart import cart_bp

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///ecommerce.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(products_bp, url_prefix="/api/products")
app.register_blueprint(orders_bp, url_prefix="/api/orders")
app.register_blueprint(cart_bp, url_prefix="/api/cart")

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
