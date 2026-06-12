from URLFeatureExtraction import featureExtraction
import pickle
import numpy as np

with open("XGBoostClassifier_new.pkl", "rb") as f:
    model = pickle.load(f)

for u in ["http://google.com", "https://microsoft.com", "http://adplife.com", "http://kurortnoye.com.ua"]:
    features = featureExtraction(u)
    features_np = np.array(features).reshape(1, -1)
    pred = model.predict(features_np)
    res = "Phishing" if pred[0] == 1 else "Legitimate"
    print(f"{u} -> {res} {features}")
