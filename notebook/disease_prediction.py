import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("../dataset/disease_data.csv")

# Encode Disease Names
encoder = LabelEncoder()
df["Disease"] = encoder.fit_transform(df["Disease"])

# Features
X = df[
    [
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
]

# Target
y = df["Disease"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Model
model = LogisticRegression(max_iter=5000)
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

# ==========================
# Header
# ==========================

print("\n🩺 ===============================================")
print("      SMART HEALTH DISEASE PREDICTION SYSTEM")
print("             (रोग पहचान प्रणाली)")
print("================================================ 🩺")

print(f"\n🎯 Model Accuracy: {accuracy:.2f}")

print("\n📋 Please Enter Patient Details")
print("   (कृपया मरीज की जानकारी भरें)")
print("--------------------------------------------------")

# ==========================
# User Input
# ==========================

age = int(input("\n👤 Enter Age (उम्र): "))

fever = int(input("🌡️ Do you have Fever? (क्या आपको बुखार है?) [1=Yes, 0=No]: "))
cough = int(input("🤧 Do you have Cough? (क्या आपको खांसी है?) [1=Yes, 0=No]: "))
sore_throat = int(input("😖 Do you have Sore Throat? (क्या आपको गले में दर्द है?) [1=Yes, 0=No]: "))
headache = int(input("🤕 Do you have Headache? (क्या आपको सिर दर्द है?) [1=Yes, 0=No]: "))
body_pain = int(input("💪 Do you have Body Pain? (क्या आपको शरीर में दर्द है?) [1=Yes, 0=No]: "))
fatigue = int(input("😴 Do you feel Fatigue? (क्या आपको थकान महसूस होती है?) [1=Yes, 0=No]: "))
breathing_problem = int(input("😮‍💨 Do you have Breathing Problem? (क्या आपको सांस लेने में परेशानी है?) [1=Yes, 0=No]: "))
diabetes = int(input("🍬 Do you have Diabetes? (क्या आपको मधुमेह है?) [1=Yes, 0=No]: "))
high_bp = int(input("🩸 Do you have High Blood Pressure? (क्या आपको उच्च रक्तचाप है?) [1=Yes, 0=No]: "))

# ==========================
# Prediction
# ==========================

input_data = pd.DataFrame(
    [[
        age,
        fever,
        cough,
        sore_throat,
        headache,
        body_pain,
        fatigue,
        breathing_problem,
        diabetes,
        high_bp
    ]],
    columns=[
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
)

prediction = model.predict(input_data)

disease_name = encoder.inverse_transform(prediction)

# ==========================
# Result Section
# ==========================

print("\n")
print("🏥 ===============================================")
print("           DISEASE PREDICTION RESULT")
print("              (रोग पहचान परिणाम)")
print("================================================ 🏥")

print(f"\n🧾 Possible Disease (संभावित बीमारी): {disease_name[0]}")

# ==========================
# Health Advice
# ==========================

print("\n💡 Health Advice (स्वास्थ्य सलाह)")
print("--------------------------------------------------")

if disease_name[0] == "Flu":
    print("🤒 Take adequate rest")
    print("💧 Drink plenty of water")
    print("🍲 Eat nutritious food")
    print("👨‍⚕️ Consult a doctor if symptoms worsen")

elif disease_name[0] == "Common Cold":
    print("☕ Drink warm fluids")
    print("😴 Take proper rest")
    print("🌿 Avoid cold exposure")
    print("💧 Stay hydrated")

elif disease_name[0] == "Hypertension":
    print("🧂 Reduce salt intake")
    print("🚶 Exercise regularly")
    print("❤️ Monitor blood pressure")
    print("👨‍⚕️ Follow medical advice")

elif disease_name[0] == "Diabetes Risk":
    print("🍎 Follow a healthy diet")
    print("🚶 Daily exercise is recommended")
    print("🩸 Get blood sugar checked")
    print("👨‍⚕️ Consult a healthcare professional")

else:
    print("✅ No major disease detected")
    print("🥗 Maintain a healthy lifestyle")
    print("🏃 Stay active and exercise regularly")
    print("💧 Drink sufficient water daily")

# ==========================
# Disclaimer
# ==========================

print("\n⚠️ IMPORTANT DISCLAIMER")
print("--------------------------------------------------")
print("This is an AI/ML based prediction system.")
print("यह केवल मशीन लर्निंग आधारित अनुमान है।")
print("It is NOT a replacement for professional medical advice.")
print("यह किसी डॉक्टर की सलाह का विकल्प नहीं है।")
print("For serious symptoms, consult a qualified doctor immediately.")
print("गंभीर समस्या होने पर तुरंत डॉक्टर से संपर्क करें।")

print("\n🙏 Thank You for Using Smart Health Disease Prediction System") 