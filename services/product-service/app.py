# product service - shows list of products

from flask import Flask

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop",     "price": 999},
    {"id": 2, "name": "Headphones", "price": 199},
    {"id": 3, "name": "Mouse",      "price": 29}
]

@app.route('/health')
def health():
    return "OK", 200

@app.route('/api/products')
def get_products():
    return str(products)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
