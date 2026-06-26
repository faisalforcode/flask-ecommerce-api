# Flask E-Commerce API

A sample REST API built with Flask and SQLite covering products, cart, and orders.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

## Endpoints

### Products
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/products/` | List all products (filter by `?category=`) |
| GET | `/api/products/<id>` | Get a product |
| POST | `/api/products/` | Create a product |
| PUT | `/api/products/<id>` | Update a product |
| DELETE | `/api/products/<id>` | Delete a product |

### Cart
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/cart/<session_id>` | View cart |
| POST | `/api/cart/<session_id>` | Add item to cart |
| DELETE | `/api/cart/<session_id>/<item_id>` | Remove item |
| DELETE | `/api/cart/<session_id>` | Clear cart |

### Orders
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/orders/` | List all orders |
| GET | `/api/orders/<id>` | Get an order |
| POST | `/api/orders/` | Place an order |
| PATCH | `/api/orders/<id>/status` | Update order status |

## Example

```bash
# Create a product
curl -X POST http://localhost:5000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop", "price": 999.99, "stock": 10, "category": "electronics"}'

# Add to cart
curl -X POST http://localhost:5000/api/cart/session123 \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}'

# Place an order
curl -X POST http://localhost:5000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{"items": [{"product_id": 1, "quantity": 1}]}'
```
