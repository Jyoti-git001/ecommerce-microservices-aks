# user service - handles user data for my ecommerce platform

from flask import Flask

app = Flask(__name__)

# sample users list
users = [
    {"id": 1, "name": "Alice", "email": "alice@gmail.com"},
    {"id": 2, "name": "Bob",   "email": "bob@gmail.com"}
]

@app.route('/health')
def health():
    return "OK", 200

@app.route('/api/users')
def get_users():
    return str(users)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
