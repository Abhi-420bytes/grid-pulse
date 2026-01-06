from flask import Flask, jsonify
from flask_cors import CORS   # ✅ Import CORS
import random

app = Flask(__name__)
CORS(app)  # ✅ Allow frontend (React) to connect

# Simulated cloud datacenters
nodes = [
    {"node": "AWS-East", "solar": 0, "wind": 0, "battery": 0, "load": 0, "assigned": 0},
    {"node": "Azure-West", "solar": 0, "wind": 0, "battery": 0, "load": 0, "assigned": 0},
    {"node": "GCP-Europe", "solar": 0, "wind": 0, "battery": 0, "load": 0, "assigned": 0},
    {"node": "Oracle-Asia", "solar": 0, "wind": 0, "battery": 0, "load": 0, "assigned": 0},
]

def update_nodes():
    """Simulate renewable energy data and load balancing."""
    for node in nodes:
        node["solar"] = random.randint(50, 300)
        node["wind"] = random.randint(30, 200)
        node["battery"] = random.randint(10, 100)
        node["load"] = random.randint(100, 400)

    # Sort nodes based on renewable capacity
    sorted_nodes = sorted(nodes, key=lambda n: n["solar"] + n["wind"] + n["battery"], reverse=True)
    energy_budget = 1000  # total available energy for scheduling

    # Assign energy intelligently
    for node in sorted_nodes:
        capacity = node["solar"] + node["wind"] + (node["battery"] * 2)
        if energy_budget > 0:
            node["assigned"] = min(node["load"], capacity, energy_budget)
            energy_budget -= node["assigned"]
        else:
            node["assigned"] = 0

@app.route("/nodes")
def get_nodes():
    update_nodes()
    return jsonify(nodes)

@app.route("/")
def home():
    return jsonify({
        "endpoints": ["/nodes"],
        "message": "🌱 Green Energy Scheduler Running Successfully"
    })

if __name__ == "__main__":
    app.run(port=55809)

