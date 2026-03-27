from flask import Flask, jsonify

app = Flask(__name__)

# In-memory data
customers = {
    1: {"name": "John", "orders": [101, 102]},
    2: {"name": "Alice", "orders": [103]}
}

@app.route('/customers/<int:id>/orders', methods=['GET'])
def get_customer_orders(id):
    customer = customers.get(id)
    if not customer:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify({"orders": customer["orders"]})

if __name__ == '__main__':
    app.run(port=5000)