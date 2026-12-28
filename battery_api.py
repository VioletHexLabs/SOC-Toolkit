
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Garden Monitoring API Online"
    })

@app.route("/battery/<float:voltage>")
def battery_status(voltage):

    if voltage < 11.5:
        status = "Battery Low"

    elif voltage < 12.2:
        status = "Battery Moderate"

    else:
        status = "Battery Healthy"

    return jsonify({
        "voltage": voltage,
        "status": status
    })

@app.route("/pump")
def pump_status():
    return jsonify({
        "pump": "Garden Irrigation Pump",
        "status": "Ready",
        "running": False
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

