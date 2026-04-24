# payment service - handles payments for orders

from flask import Flask

app = Flask(__name__)

payments = [
    {"id": 1, "order_id": 1, "amount": 199, "status": "completed"},
    {"id": 2, "order_id": 2, "amount": 999, "status": "pending"}
]

@app.route('/health')
def health():
    return "OK", 200

@app.route('/api/payments')
def get_payments():
    return str(payments)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004)
