from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# In-memory data
orders = {
    101: {"status": "Pending"},
    102: {"status": "Shipped"},
    103: {"status": "Delivered"}
}

@app.route('/')
def home():
    return "Order Service is Running!"

@app.route('/orders/<int:id>', methods=['PUT'])
def update_order(id):
    if id not in orders:
        return jsonify({"error": "Order not found"}), 404

    data = request.get_json()

    if not data or "status" not in data:
        return jsonify({"error": "Status is required"}), 400

    orders[id]["status"] = data["status"]

    return jsonify({
        "message": "Order updated successfully",
        "order": orders[id]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 10000)))