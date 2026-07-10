import os
import joblib
import pandas as pd

from io import BytesIO
from datetime import datetime

from flask import (
    Flask,
    render_template,
    request,
    send_file
)

# ==================================================
# ReportLab
# ==================================================

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)

from reportlab.lib.enums import TA_CENTER

from reportlab.lib import colors

# ==================================================
# Flask App
# ==================================================

app = Flask(__name__)

app.secret_key = "healthsense_ai_secret_key"

# ==================================================
# Latest Report
# ==================================================

latest_report = {}

# ==================================================
# Load ML Model
# ==================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "model"
)

model = joblib.load(
    os.path.join(
        MODEL_DIR,
        "disease_model.pkl"
    )
)

encoder = joblib.load(
    os.path.join(
        MODEL_DIR,
        "label_encoder.pkl"
    )
)

feature_columns = joblib.load(
    os.path.join(
        MODEL_DIR,
        "feature_columns.pkl"
    )
)

# ==================================================
# PDF Styles
# ==================================================

styles = getSampleStyleSheet()

TITLE_STYLE = ParagraphStyle(

    "TitleStyle",

    parent=styles["Title"],

    alignment=TA_CENTER,

    fontSize=24,

    textColor=colors.HexColor("#0D47A1"),

    spaceAfter=10

)

SUBTITLE_STYLE = ParagraphStyle(

    "SubtitleStyle",

    parent=styles["Heading2"],

    alignment=TA_CENTER,

    fontSize=13,

    textColor=colors.grey,

    spaceAfter=20

)

SECTION_STYLE = ParagraphStyle(

    "SectionStyle",

    parent=styles["Heading2"],

    textColor=colors.white,

    backColor=colors.HexColor("#1565C0"),

    leftIndent=5,

    spaceBefore=15,

    spaceAfter=10

)

BODY_STYLE = ParagraphStyle(

    "BodyStyle",

    parent=styles["BodyText"],

    fontSize=11,

    leading=18,

    spaceAfter=6

)

FOOTER_STYLE = ParagraphStyle(

    "FooterStyle",

    parent=styles["BodyText"],

    alignment=TA_CENTER,

    fontSize=9,

    textColor=colors.grey

)

# ==================================================
# Health Advice
# ==================================================

HEALTH_ADVICE = {

    "Flu":
    "Take proper rest, drink plenty of fluids and consult a doctor if symptoms worsen.",

    "Common Cold":
    "Drink warm fluids, take proper rest and stay hydrated.",

    "Hypertension":
    "Reduce salt intake, exercise regularly and monitor blood pressure.",

    "Diabetes Risk":
    "Maintain a healthy diet, exercise daily and monitor blood sugar."

}

# ==================================================
# Doctor Recommendation
# ==================================================

DOCTOR_RECOMMENDATION = {

    "Flu":
    "General Physician",

    "Common Cold":
    "General Physician",

    "Hypertension":
    "Cardiologist",

    "Diabetes Risk":
    "Endocrinologist"

}
# ==================================================
# Home Route
# ==================================================

@app.route("/", methods=["GET", "POST"])
def home():

    global latest_report

    prediction = None
    confidence = None
    risk = None
    advice = None
    doctor = None

    user_name = ""
    bmi = ""

    if request.method == "POST":

        try:

            age_text = request.form.get(
                "age",
                ""
            ).strip()

            if not age_text:

                raise ValueError(
                    "Please enter your age."
                )

            age = int(age_text)

            user_name = request.form.get(
                "name",
                ""
            ).strip()

            height = float(
                request.form.get(
                    "height",
                    0
                ) or 0
            )

            weight = float(
                request.form.get(
                    "weight",
                    0
                ) or 0
            )

            if height > 0 and weight > 0:

                bmi = round(
                    weight /
                    ((height / 100) ** 2),
                    1
                )

            else:

                bmi = "N/A"

            input_data = {

                "Age": age,

                "Fever":
                1 if request.form.get("fever") else 0,

                "Cough":
                1 if request.form.get("cough") else 0,

                "SoreThroat":
                1 if request.form.get("sore_throat") else 0,

                "Headache":
                1 if request.form.get("headache") else 0,

                "BodyPain":
                1 if request.form.get("body_pain") else 0,

                "Fatigue":
                1 if request.form.get("fatigue") else 0,

                "BreathingProblem":
                1 if request.form.get("breathing_problem") else 0,

                "Diabetes":
                1 if request.form.get("diabetes") else 0,

                "HighBP":
                1 if request.form.get("high_bp") else 0

            }

            input_df = pd.DataFrame(
                [input_data]
            )[feature_columns]

            prediction_encoded = model.predict(
                input_df
            )

            probability = model.predict_proba(
                input_df
            )

            prediction = encoder.inverse_transform(
                prediction_encoded
            )[0]

            confidence = round(
                probability.max() * 100,
                2
            )

            if confidence >= 85:

                risk = "Low Risk"

            elif confidence >= 70:

                risk = "Medium Risk"

            else:

                risk = "High Risk"

            advice = HEALTH_ADVICE.get(

                prediction,

                "Maintain a healthy lifestyle and consult a doctor."

            )

            doctor = DOCTOR_RECOMMENDATION.get(

                prediction,

                "General Physician"

            )

            latest_report.clear()

            latest_report.update({

                "name": user_name,

                "age": age,

                "bmi": bmi,

                "disease": prediction,

                "confidence": confidence,

                "risk": risk,

                "doctor": doctor,

                "advice": advice,

                "date": datetime.now().strftime(
                    "%d-%m-%Y %I:%M %p"
                )

            })

            print(latest_report)

        except Exception as e:

            prediction = "Error"

            confidence = 0

            risk = "N/A"

            doctor = "N/A"

            advice = str(e)

    return render_template(

        "index.html",

        prediction=prediction,

        confidence=confidence,

        risk=risk,

        advice=advice,

        doctor=doctor,

        user_name=user_name,

        bmi=bmi

    )
# ==================================================
# Download PDF Report
# ==================================================

@app.route("/download-report")
def download_report():

    if not latest_report:

        return "No Report Available."

    buffer = BytesIO()

    doc = SimpleDocTemplate(

        buffer,

        rightMargin=30,

        leftMargin=30,

        topMargin=30,

        bottomMargin=30

    )

    story = []

    # ==================================================
    # Header
    # ==================================================

    story.append(

        Paragraph(

            "HealthSense AI",

            TITLE_STYLE

        )

    )

    story.append(

        Paragraph(

            "Smart Health Disease Prediction Report",

            SUBTITLE_STYLE

        )

    )

    story.append(

        Spacer(1,20)

    )

    # ==================================================
    # Patient Information
    # ==================================================

    story.append(

        Paragraph(

            "PATIENT INFORMATION",

            SECTION_STYLE

        )

    )

    patient_data = [

        [

            "Patient Name",

            latest_report.get(

                "name",

                "N/A"

            )

        ],

        [

            "Age",

            str(

                latest_report.get(

                    "age",

                    "N/A"

                )

            )

        ],

        [

            "BMI",

            str(

                latest_report.get(

                    "bmi",

                    "N/A"

                )

            )

        ],

        [

            "Generated On",

            latest_report.get(

                "date",

                "N/A"

            )

        ]

    ]

    patient_table = Table(

        patient_data,

        colWidths=[170,280]

    )

    patient_table.setStyle(

        TableStyle([

            (

                "BACKGROUND",

                (0,0),

                (0,-1),

                colors.HexColor("#1565C0")

            ),

            (

                "TEXTCOLOR",

                (0,0),

                (0,-1),

                colors.white

            ),

            (

                "BACKGROUND",

                (1,0),

                (1,-1),

                colors.whitesmoke

            ),

            (

                "GRID",

                (0,0),

                (-1,-1),

                1,

                colors.grey

            ),

            (

                "FONTNAME",

                (0,0),

                (-1,-1),

                "Helvetica-Bold"

            ),

            (

                "BOTTOMPADDING",

                (0,0),

                (-1,-1),

                8

            ),

            (

                "TOPPADDING",

                (0,0),

                (-1,-1),

                8

            )

        ])

    )

    story.append(

        patient_table

    )

    story.append(

        Spacer(

            1,

            20

        )

    )

    # ==================================================
    # Prediction Summary
    # ==================================================

    story.append(

        Paragraph(

            "PREDICTION SUMMARY",

            SECTION_STYLE

        )

    )
    summary_data = [

        [
            "Predicted Disease",
            latest_report.get(
                "disease",
                "N/A"
            )
        ],

        [
            "Confidence",
            f"{latest_report.get('confidence','N/A')} %"
        ],

        [
            "Risk Level",
            latest_report.get(
                "risk",
                "N/A"
            )
        ],

        [
            "Recommended Doctor",
            latest_report.get(
                "doctor",
                "N/A"
            )
        ]

    ]

    summary_table = Table(

        summary_data,

        colWidths=[170,280]

    )

    summary_table.setStyle(

        TableStyle([

            (
                "BACKGROUND",
                (0,0),
                (0,-1),
                colors.HexColor("#0D47A1")
            ),

            (
                "TEXTCOLOR",
                (0,0),
                (0,-1),
                colors.white
            ),

            (
                "BACKGROUND",
                (1,0),
                (1,-1),
                colors.beige
            ),

            (
                "GRID",
                (0,0),
                (-1,-1),
                1,
                colors.grey
            ),

            (
                "FONTNAME",
                (0,0),
                (-1,-1),
                "Helvetica-Bold"
            ),

            (
                "BOTTOMPADDING",
                (0,0),
                (-1,-1),
                8
            ),

            (
                "TOPPADDING",
                (0,0),
                (-1,-1),
                8
            )

        ])

    )

    story.append(

        summary_table

    )

    story.append(

        Spacer(
            1,
            20
        )

    )

    # ==================================================
    # Health Advice
    # ==================================================

    story.append(

        Paragraph(

            "HEALTH ADVICE",

            SECTION_STYLE

        )

    )

    story.append(

        Paragraph(

            latest_report.get(

                "advice",

                "No Advice Available."

            ),

            BODY_STYLE

        )

    )

    story.append(

        Spacer(
            1,
            20
        )

    )
    # ==================================================
    # Disclaimer
    # ==================================================

    story.append(

        Paragraph(

            "DISCLAIMER",

            SECTION_STYLE

        )

    )

    story.append(

        Paragraph(

            "This report is generated using an Artificial Intelligence and Machine Learning prediction model. "
            "It is intended only for educational purposes and should not be considered as a medical diagnosis. "
            "Please consult a qualified healthcare professional for proper diagnosis and treatment.",

            BODY_STYLE

        )

    )

    story.append(

        Spacer(
            1,
            20
        )

    )

    # ==================================================
    # Footer
    # ==================================================

    story.append(

        Paragraph(

            "Generated by HealthSense AI",

            FOOTER_STYLE

        )

    )

    story.append(

        Paragraph(

            "© 2026 HealthSense AI | Smart Healthcare using Artificial Intelligence created by priyansh chaturvedi ",

            FOOTER_STYLE

        )

    )

    # ==================================================
    # Build PDF
    # ==================================================

    doc.build(

        story

    )

    buffer.seek(

        0

    )

    return send_file(

        buffer,

        as_attachment=True,

        download_name="HealthSense_AI_Report.pdf",

        mimetype="application/pdf"

    )


# ==================================================
# Run App
# ==================================================

if __name__ == "__main__":

    print(

        "HealthSense AI Server Started..."

    )

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )
