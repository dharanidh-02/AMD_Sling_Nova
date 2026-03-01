from flask import Flask, jsonify, request
from flask_cors import CORS
import datetime
import random

app = Flask(__name__)
CORS(app)

# Mock In-Memory DB for Demo
DEVICES = []
COMPONENTS = []
IMPACT = {
    "e_waste_saved": 1450.5,
    "co2_reduced": 12.4,
    "money_saved": 45210.0,
    "trees_planted": 520
}

def seed_demo_data():
    categories = ["Fan", "Laptop", "Printer", "AC Unit"]
    for i in range(200):
        DEVICES.append({
            "id": f"DEV-{1000 + i}",
            "name": f"{random.choice(categories)} {i}",
            "category": random.choice(categories),
            "install_date": "2023-01-01",
            "usage_hours": round(random.uniform(500, 5000), 1),
            "health_score": round(random.uniform(10, 100), 1),
            "failure_risk": round(random.uniform(0, 100), 1),
            "rul": round(random.uniform(0, 400), 1)
        })

seed_demo_data()

@app.route("/", methods=["GET"])
def root():
    return jsonify({"message": "Welcome to the Circular Economy Dashboard API (Flask)"})

@app.route("/devices", methods=["POST"])
def create_device():
    data = request.json
    new_device = {
        **data,
        "id": f"DEV-{random.randint(1000, 9999)}",
        "health_score": round(random.uniform(85, 100), 1),
        "failure_risk": round(random.uniform(0, 15), 1),
        "rul": round(random.uniform(100, 300), 1)
    }
    DEVICES.append(new_device)
    return jsonify(new_device), 201

@app.route("/devices", methods=["GET"])
def get_devices():
    return jsonify(DEVICES)

@app.route("/devices/<device_id>", methods=["GET"])
def get_device(device_id):
    device = next((d for d in DEVICES if d["id"] == device_id), None)
    if not device:
        return jsonify({"error": "Device not found"}), 404
    return jsonify(device)

import requests

ML_SERVICE_URL = "http://localhost:8001"

@app.route("/predict-health", methods=["POST"])
def predict_health():
    device_id = request.args.get("device_id") or request.json.get("device_id")
    
    # Get device data from our "DB"
    device = next((d for d in DEVICES if d["id"] == device_id), None)
    
    # Prepare telemetry data for ML service
    # In a real app, this would come from sensors/DB
    telemetry_data = {
        "usage_hours": device["usage_hours"] if device else 1000,
        "voltage_avg": 220.0,
        "temp_avg": 40.0,
        "load_avg": 0.5
    }

    try:
        response = requests.post(f"{ML_SERVICE_URL}/predict-health", json=telemetry_data, timeout=5)
        if response.status_code == 200:
            prediction = response.json()
            return jsonify({
                "device_id": device_id,
                **prediction
            })
    except Exception as e:
        print(f"ML Service connection failed: {e}")

    # Fallback to mock if ML service is down
    return jsonify({
        "device_id": device_id,
        "risk": round(random.uniform(0, 100), 1),
        "rul": round(random.uniform(0, 365), 1),
        "class": "Nominal (Fallback)",
        "confidence": 0.5,
        "error": "ML Service Unavailable"
    })

@app.route("/impact", methods=["GET"])
def get_impact():
    return jsonify(IMPACT)

@app.route("/marketplace/match", methods=["GET"])
def get_matches():
    return jsonify([
        {"item": "Battery pack X1", "score": 94, "location": "Lab A"},
        {"item": "Logic Board Pro", "score": 88, "location": "Lab B"}
    ])

@app.route("/scan-component", methods=["POST"])
def scan_component():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    try:
        # Forward file to ML service
        files = {'file': (file.filename, file.read(), file.content_type)}
        response = requests.post(f"{ML_SERVICE_URL}/scan-component", files=files, timeout=10)
        if response.status_code == 200:
            return jsonify(response.json())
    except Exception as e:
        print(f"ML Service scan failed: {e}")

    # Fallback mock for UI demo
    return jsonify({
        "components": [
            {"type": "Battery", "confidence": 0.98, "status": "Good", "box": [10, 10, 40, 40]},
            {"type": "PCB Board", "confidence": 0.92, "status": "Fair", "box": [50, 20, 30, 50]},
            {"type": "IC Chip", "confidence": 0.95, "status": "Excellent", "box": [30, 30, 15, 15]},
            {"type": "Capacitor", "confidence": 0.88, "status": "Good", "box": [70, 10, 10, 20]},
            {"type": "Resistor", "confidence": 0.85, "status": "Excellent", "box": [10, 70, 20, 10]}
        ],
        "reusability": random.randint(80, 95),
        "category": "Electronic Hardware (Fallback)"
    })

if __name__ == "__main__":
    print(f"Starting Circular Backend on http://127.0.0.1:8000")
    app.run(host="127.0.0.1", port=8000, debug=True)
