import pickle
import xgboost as xgb

print("Trying to load model...")
try:
    with open("XGBoostClassifier.pickle.dat", "rb") as f:
        model = pickle.load(f)
    print("Model loaded successfully!")
    print(type(model))
    
    # Save it explicitly as an XGBoost JSON model
    model.save_model("xgb_model.json")
    print("Saved as JSON successfully.")

except Exception as e:
    print(f"Failed: {e}")

