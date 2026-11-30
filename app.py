"""
FraudShieldAI Flask application.

Public demo endpoints:
    GET  /        - chat interface
    POST /predict - analyze one message and return a prediction

Submitted message text is processed in memory for the prediction and is
not written to an application database or exposed through a history API.
"""

import os
from flask import Flask, jsonify, render_template, request
import predict

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict_route():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Please send a valid JSON request."}), 400

    raw_message = data.get("message", "")
    if not isinstance(raw_message, str):
        return jsonify({"error": "Message text is required."}), 400

    message = raw_message.strip()
    if not message:
        return jsonify({"error": "Message text is required."}), 400
    if len(message) > 1000:
        return jsonify({"error": "Messages must be 1000 characters or fewer."}), 400

    try:
        result = predict.analyze_message(message)
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify(
            {"error": "Prediction is temporarily unavailable. Please try again."}
        ), 500

    return jsonify(
        {
            "scam_status": result["prediction"],
            "fraud_type": result["fraud_type"],
            "confidence": result["confidence"],
            "risk_score": result["risk_score"],
            "risk_level": result["risk_level"],
            "advice": result["advice"],
            "emergency_steps": result["emergency_steps"],
        }
    )


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
