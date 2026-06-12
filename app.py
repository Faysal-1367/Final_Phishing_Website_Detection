from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

import pandas as pd
import joblib

from src.feature_extraction import extract_features

app = Flask(__name__)
CORS(app)

# Load Model
model = joblib.load(
    "models/random_forest.pkl"
)

print("Model Features:", model.n_features_in_)


@app.route("/")
def home():
    return render_template(
        "index.html"
    )


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    url = data.get("url")

    if not url:
        return jsonify({
            "error": "URL is required"
        }), 400

    features = pd.DataFrame(
        [extract_features(url)]
    )

    #print("\n====================")
    #print("URL:", url)
    #print(features)

    #print("Feature Count:", len(features.columns))

    #print("\nColumns:")
    #print(features.columns.tolist())

    #print("\nValues:")
    #print(features.iloc[0].to_dict())

    # Hybrid Rules
    if (
    features["has_ip"][0] == 1
    or features["suspicious_score"][0] >= 2
):
        prediction = 1
        confidence = 99.0

    else:

        prediction = model.predict(
            features
        )[0]

        probability = model.predict_proba(
            features
        )[0]

        confidence = round(
            max(probability) * 100,
            2
        )

        #print("Prediction Value:", prediction)
        #print("Probabilities:", probability)
        #print("Confidence:", confidence)
    
    if prediction == 0:
      result = "Legitimate"
    else:
      result = "Phishing"

      #print("Prediction:", prediction)
      #print("Result:", result)

    return jsonify({
        "url": url,
        "prediction": result,
        "confidence": confidence
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )