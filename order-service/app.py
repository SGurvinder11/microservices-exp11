from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory data
orders = {
    101: {"status": "Pending"},
    102: {"status": "Shipped"},
    103: {"status": "Delivered"}
}

@app.route('/orders/<int:id>', methods=['PUT'])
def update_order(id):
    if id not in orders:
        return jsonify({"error": "Order not found"}), 404
    
    data = request.json
    orders[id]["status"] = data.get("status", orders[id]["status"])
    
    return jsonify({"message": "Order updated", "order": orders[id]})

if __name__ == '__main__':
    app.run(port=5001)