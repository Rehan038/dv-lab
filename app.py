import os
import socket

from flask import Flask, jsonify, request

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "dev")


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return round(celsius * 9 / 5 + 32, 1)


@app.route("/")
def home():
    return (
        "<html><body style='font-family:sans-serif;text-align:center;"
        "margin-top:60px'>"
        "<h1>DevOps CI/CD Demo - v4</h1>"
        f"<p>Version: <b>{VERSION}</b></p>"
        f"<p style='color:#888'>Served by {socket.gethostname()}</p>"
        "</body></html>"
    )


@app.route("/api/convert")
def convert():
    try:
        celsius = float(request.args.get("c", ""))
    except ValueError:
        return jsonify(error="query parameter c must be a number"), 400
    return jsonify(celsius=celsius, fahrenheit=celsius_to_fahrenheit(celsius))


@app.route("/healthz")
def healthz():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
