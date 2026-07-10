import pandas as pd
import random

data = []

for i in range(100000):
    age = random.randint(18, 80)

    fever = random.randint(0, 1)
    cough = random.randint(0, 1)
    sore_throat = random.randint(0, 1)
    headache = random.randint(0, 1)
    body_pain = random.randint(0, 1)
    fatigue = random.randint(0, 1)
    breathing_problem = random.randint(0, 1)
    diabetes = random.randint(0, 1)
    high_bp = random.randint(0, 1)

    # Disease Rules
    if fever and cough and sore_throat:
        disease = "Flu"

    elif cough and sore_throat:
        disease = "Common Cold"

    elif high_bp and age > 45:
        disease = "Hypertension"

    elif diabetes:
        disease = "Diabetes Risk"

    else:
        disease = "Healthy"

    data.append([
        age,
        fever,
        cough,
        sore_throat,
        headache,
        body_pain,
        fatigue,
        breathing_problem,
        diabetes,
        high_bp,
        disease
    ])

df = pd.DataFrame(
    data,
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
        "HighBP",
        "Disease"
    ]
)

df.to_csv("../dataset/disease_data.csv", index=False)

print("✅ Dataset Generated Successfully!")
print("Rows:", len(df)) 