import os
import joblib
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# ==========================================
# Load Dataset
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, "..", "dataset", "disease_data.csv")
MODEL_DIR = os.path.join(BASE_DIR, "..", "model")

os.makedirs(MODEL_DIR, exist_ok=True)

df = pd.read_csv(DATASET_PATH)

# ==========================================
# Encode Target
# ==========================================

encoder = LabelEncoder()

df["Disease"] = encoder.fit_transform(df["Disease"])

# ==========================================
# Features & Target
# ==========================================

FEATURE_COLUMNS = [
    "Age",
    "Fever",
    "Cough",
    "SoreThroat",
    "Headache",
    "BodyPain",
    "Fatigue",
    "BreathingProblem",
    "Diabetes",
    "HighBP"
]

X = df[FEATURE_COLUMNS]
y = df["Disease"]

# ==========================================
# Train Model
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

model = LogisticRegression(max_iter=5000)

model.fit(X_train, y_train)

# ==========================================
# Evaluate
# ==========================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"\n✅ Model Accuracy : {accuracy:.2%}")

# ==========================================
# Save Model
# ==========================================

joblib.dump(model, os.path.join(MODEL_DIR, "disease_model.pkl"))

joblib.dump(encoder, os.path.join(MODEL_DIR, "label_encoder.pkl"))

joblib.dump(FEATURE_COLUMNS, os.path.join(MODEL_DIR, "feature_columns.pkl"))

print("\n💾 Files Saved Successfully!")

print("✔ disease_model.pkl")

print("✔ label_encoder.pkl")

print("✔ feature_columns.pkl")
