import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv(r"C:\PRACTICE DS PROJECT\MEDICAL EMERGENCY\Health Data\health_dataset.csv")

X = df[["glucose", "haemoglobin", "cholesterol"]]
y = df["condition"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "health_model.pkl")

print("Model trained successfully!")