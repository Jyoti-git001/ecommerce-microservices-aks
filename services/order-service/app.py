# order service - manages orders placed by users

from flask import Flask, request

app = Flask(__name__)

orders = [
    {"id": 1, "user_id": 1, "product_id": 2, "status": "delivered"},
    {"id": 2, "user_id": 2, "product_id": 1, "status": "processing"}
]

@app.route('/health')
def health():
    return "OK", 200

@app.route('/api/orders')
def get_orders():
    return str(orders)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
