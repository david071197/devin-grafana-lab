from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import sqlite3
import time

app = Flask(__name__)

metrics = PrometheusMetrics(app)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/orders")
def orders():

    # Problema intencional:
    # simulamos una operación lenta
    time.sleep(2)

    return jsonify({
        "orders": [
            {"id": 1, "product": "Laptop"},
            {"id": 2, "product": "Mouse"},
            {"id": 3, "product": "Keyboard"}
        ]
    })


@app.route("/users")
def users():

    return jsonify({
        "users": [
            {"id": 1, "name": "David"},
            {"id": 2, "name": "Carlos"}
        ]
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )