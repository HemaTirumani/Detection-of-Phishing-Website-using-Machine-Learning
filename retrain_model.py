import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import pickle
import os

# Load data
data = pd.read_csv('DataFiles/5.urldata.csv')
print(f"Data shape: {data.shape}")

# Drop the Domain column as per original notebook
if 'Domain' in data.columns:
    data = data.drop(['Domain'], axis=1)

# Drop fatally biased columns that overfit the dataset
if 'URL_Length' in data.columns:
    data = data.drop(['URL_Length'], axis=1)
if 'URL_Depth' in data.columns:
    data = data.drop(['URL_Depth'], axis=1)

# Features and target
y = data['Label']
X = data.drop('Label', axis=1)

print(f"Features: {X.columns.tolist()}")

# Train test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=12)

# Train XGBoost
print("Training new XGBoost Classifier...")
xgb = XGBClassifier(learning_rate=0.4, max_depth=7)
xgb.fit(X_train, y_train)

# Evaluate
from sklearn.metrics import accuracy_score
y_pred = xgb.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred)}")

# Save the model
model_path = "XGBoostClassifier_new.pkl"
with open(model_path, "wb") as f:
    pickle.dump(xgb, f)
print(f"Model successfully saved to {model_path}")
