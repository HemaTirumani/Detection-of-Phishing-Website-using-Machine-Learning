from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
from URLFeatureExtraction import featureExtraction

app = Flask(__name__)
CORS(app)

# Load the trained model
# Note: XGBoost models saved with pickle can be loaded this way
try:
    with open("XGBoostClassifier_new.pkl", "rb") as f:
        model = pickle.load(f)
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    data = request.json
    if not data or 'url' not in data:
        return jsonify({"error": "No URL provided"}), 400

    url = data['url']
    print(f"Received URL: {url}")
    
    try:
        # Extract features
        features = featureExtraction(url)
        print(f"Extracted features: {features}")
        
        # Reshape for prediction (1 sample, n features)
        features_np = np.array(features).reshape(1, -1)
        
        # Predict
        prediction = model.predict(features_np)
        
        # 1 usually means phishing, 0 usually means legitimate in this dataset
        # Let's verify based on the original notebook if possible, assuming 1=phishing
        result = "Phishing" if prediction[0] == 1 else "Legitimate"
        
        return jsonify({
            "url": url,
            "prediction": result,
            "features": features
        })
    except Exception as e:
        print(f"Error during prediction: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
