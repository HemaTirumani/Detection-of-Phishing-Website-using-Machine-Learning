from URLFeatureExtraction import featureExtraction
import pickle
import numpy as np

with open("XGBoostClassifier_new.pkl", "rb") as f:
    model = pickle.load(f)

long_url = "http://google.com/search?q=this+is+a+very+long+search+query+to+bypass+the+phishing+filter+and+make+it+long+enough"
features = featureExtraction(long_url)
features_np = np.array(features).reshape(1, -1)
pred = model.predict(features_np)
res = "Phishing" if pred[0] == 1 else "Legitimate"
print(f"Prediction for long URL: {res} {features}")
