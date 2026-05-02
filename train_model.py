import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
import joblib

# ------------------ LOAD DATA ------------------
df = pd.read_csv("dataset.csv")

# ------------------ FEATURES ------------------
X = df[[
    "Fever",
    "Cough",
    "Fatigue",
    "Difficulty Breathing",
    "Age",
    "Gender",
    "Blood Pressure",
    "Cholesterol Level"
]]

# ------------------ TARGET ------------------
y = df["Disease"]

# ------------------ ENCODING ------------------

# Yes/No → 1/0
X = X.replace({"Yes": 1, "No": 0})

# Gender
X["Gender"] = X["Gender"].map({"Male": 1, "Female": 0})

# Blood Pressure
X["Blood Pressure"] = X["Blood Pressure"].map({
    "Low": 0,
    "Normal": 1,
    "High": 2
})

# Cholesterol
X["Cholesterol Level"] = X["Cholesterol Level"].map({
    "Low": 0,
    "Normal": 1,
    "High": 2
})

# ------------------ HANDLE MISSING ------------------
X = X.fillna(0)

# ------------------ ENCODE TARGET ------------------
le = LabelEncoder()
y = le.fit_transform(y)

# ------------------ SPLIT ------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ------------------ MODEL ------------------
model = LogisticRegression(max_iter=200)

model.fit(X_train, y_train)

# ------------------ ACCURACY ------------------
accuracy = model.score(X_test, y_test)
print("Accuracy:", accuracy)

# ------------------ SAVE ------------------
joblib.dump(model, "model.pkl")
joblib.dump(le, "label_encoder.pkl")

print("Model saved successfully ✅") 