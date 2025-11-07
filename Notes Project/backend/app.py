from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app = Flask(__name__)
CORS(app)  # Enable cross-origin requests

# Load model and vectorizer
try:
    model = joblib.load("quality_model.pkl")
    vectorizer = joblib.load("vectorizer.pkl")
    print("✅ Model and vectorizer loaded successfully.")
except Exception as e:
    print("❌ Error loading model/vectorizer:", e)
    model = None
    vectorizer = None

@app.route("/predict", methods=["POST"])
def predict():
    if model is None or vectorizer is None:
        return jsonify({"error": "Model not loaded"}), 500

    try:
        data = request.get_json()
        note = data.get("note", "").strip()

        if not note:
            return jsonify({"error": "Note is required"}), 400

        vec = vectorizer.transform([note])
        prediction = model.predict(vec)[0]

        return jsonify({"predicted_quality": round(prediction, 2)})
    except Exception as e:
        print("❌ Prediction error:", e)
        return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    print("🚀 Starting Flask server...")
    app.run(debug=True)

