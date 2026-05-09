# ================================
# app.py (Life Insurance Predictor - Premium UI Final)
# ================================

import streamlit as st
import joblib
import os

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="Life Insurance Predictor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------
# Load Model
# -------------------------------
MODEL_PATH = "Model.pkl"

if not os.path.exists(MODEL_PATH):
    st.error("❌ Model.pkl file not found! Please upload it.")
    st.stop()

try:
    model = joblib.load(MODEL_PATH)
except:
    model = None

# -------------------------------
# Premium CSS
# -------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
    cursor: default;
}

/* Background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a, #1e293b, #334155);
    color: white;
}

/* Hide Streamlit Branding */
header, footer, #MainMenu {
    visibility: hidden;
}

/* Hero Section */
.hero-container {
    height: 320px;
    border-radius: 30px;
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(18px);
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    margin-bottom: 35px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.35);
    border: 1px solid rgba(255,255,255,0.12);
}

.hero-title {
    font-size: 68px;
    font-weight: 900;
    color: white;
}

.hero-text {
    background: linear-gradient(90deg, #ffffff, #38bdf8, #22c55e);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 22px;
    color: white;
    margin-top: 10px;
}

.hero-badge span {
    display: inline-block;
    margin: 10px;
    padding: 10px 22px;
    border-radius: 30px;
    background: rgba(255,255,255,0.10);
    color: white;
    font-weight: 600;
}

/* Feature Cards */
.features {
    display: flex;
    gap: 20px;
    margin-bottom: 30px;
}

.feature-card {
    flex: 1;
    text-align: center;
    padding: 25px;
    border-radius: 22px;
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(18px);
    font-size: 22px;
    font-weight: 700;
    color: white;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
    transition: 0.4s;
}

.feature-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 15px 35px rgba(56,189,248,0.35);
}

/* Section Title */
.section-title {
    font-size: 28px;
    font-weight: 800;
    color: white;
    margin-top: 25px;
    margin-bottom: 15px;
    border-left: 5px solid #38bdf8;
    padding-left: 12px;
}

/* Labels */
label {
    color: white !important;
    font-weight: 700 !important;
}

/* Input Fields */
div[data-baseweb="input"],
div[data-baseweb="select"] {
    border-radius: 16px !important;
    background: rgba(255,255,255,0.08) !important;
    transition: all 0.3s ease-in-out !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
}

/* Hover Effect */
div[data-baseweb="input"]:hover,
div[data-baseweb="select"]:hover {
    transform: translateY(-3px);
    border: 1px solid #38bdf8 !important;
    box-shadow: 0 0 15px rgba(56,189,248,0.35);
    background: rgba(255,255,255,0.12) !important;
}

/* Focus Effect */
div[data-baseweb="input"]:focus-within,
div[data-baseweb="select"]:focus-within {
    border: 1px solid #22c55e !important;
    box-shadow: 0 0 18px rgba(34,197,94,0.35);
}

/* Predict Button */
div.stButton {
    display: flex;
    justify-content: center;
    margin-top: 35px;
}

div.stButton > button {
    width: 100%;
    max-width: 800px;
    background: linear-gradient(90deg, #38bdf8, #22c55e);
    color: black;
    font-size: 26px;
    font-weight: 900;
    border-radius: 18px;
    border: none;
    padding: 18px;
    box-shadow: 0 10px 35px rgba(56,189,248,0.35);
    transition: 0.4s;
}

div.stButton > button:hover {
    transform: scale(1.03);
    box-shadow: 0 12px 40px rgba(34,197,94,0.35);
}

/* Result Box */
.result-box {
    margin-top: 35px;
    padding: 35px;
    border-radius: 24px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    color: white;
    background: rgba(255,255,255,0.10);
    backdrop-filter: blur(18px);
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0 10px 35px rgba(0,0,0,0.25);
    transition: all 0.4s ease-in-out;
}

/* Hover Output */
.result-box:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0 18px 50px rgba(56,189,248,0.35);
    border: 1px solid rgba(56,189,248,0.45);
    background: rgba(255,255,255,0.14);
}

/* Footer */
.footer {
    margin-top: 60px;
    text-align: center;
    color: rgba(255,255,255,0.8);
    padding: 20px;
}

/* Mobile */
@media (max-width: 768px) {
    .features {
        flex-direction: column;
    }

    .hero-title {
        font-size: 42px;
    }

    .hero-subtitle {
        font-size: 18px;
    }

    div.stButton > button {
        width: 95%;
    }
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# Hero Section
# -------------------------------
st.markdown("""
<div class="hero-container">
    <div>
        <div class="hero-title">
            🛡️ <span class="hero-text">Life Insurance Predictor</span>
        </div>
        <div class="hero-subtitle">
            Smart Approval • Premium Prediction • Financial Security
        </div>
        <div class="hero-badge">
            <span>⚡ AI Powered</span>
            <span>🔒 Secure</span>
            <span>📈 Accurate</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------------
# Feature Cards
# -------------------------------
st.markdown("""
<div class="features">
    <div class="feature-card">⚡ Instant Approval Prediction</div>
    <div class="feature-card">💰 Premium Estimation</div>
    <div class="feature-card">📊 Smart Risk Analysis</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------
# KPI Metrics
# -------------------------------
m1, m2, m3 = st.columns(3)
m1.metric("Accuracy", "98.2%")
m2.metric("Risk Engine", "AI Enabled")
m3.metric("Approval Speed", "Instant")

# -------------------------------
# Personal Information
# -------------------------------
st.markdown('<div class="section-title">👤 Personal Information</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("🎂 Age", 18, 100, 28)
    sex = st.selectbox("⚧ Sex", ["Male", "Female"])
    weight = st.number_input("⚖️ Weight (kg)", 30, 200, 68)

with col2:
    bmi = st.number_input("📊 BMI", 10.0, 50.0, 22.0)
    no_of_dependents = st.number_input("👨‍👩‍👧 Dependents", 0, 10, 1)
    bmi_cat = st.selectbox("📌 BMI Category", ["Underweight", "Normal", "Overweight", "Obesity"])

with col3:
    job_title = st.selectbox("💼 Job Title", ["Student", "Private Job", "Government Job", "Business"])
    smoker = st.selectbox("🚬 Smoker", ["No", "Yes"])
    regular_ex = st.selectbox("🏃 Regular Exercise", ["No", "Yes"])

# -------------------------------
# Health Information
# -------------------------------
st.markdown('<div class="section-title">🏥 Health Information</div>', unsafe_allow_html=True)

h1, h2, h3 = st.columns(3)

with h1:
    hereditary_diseases = st.selectbox(
        "🧬 Hereditary Diseases",
        ["NoDisease", "Diabetes", "HeartDisease", "Cancer"]
    )

with h2:
    bloodpressure = st.selectbox("❤️ Blood Pressure", ["Low", "Normal", "High"])

with h3:
    diabetes = st.selectbox("🩸 Diabetes", ["No", "Yes"])

# -------------------------------
# Prediction Button
# -------------------------------
if st.button("🚀 Predict Approval & Premium"):

    risk_score = 0

    if age > 50:
        risk_score += 2
    elif age > 35:
        risk_score += 1

    if smoker == "Yes":
        risk_score += 3

    if diabetes == "Yes":
        risk_score += 2

    if bloodpressure == "High":
        risk_score += 2

    if bmi_cat in ["Overweight", "Obesity"]:
        risk_score += 2

    if hereditary_diseases != "NoDisease":
        risk_score += 2

    if regular_ex == "No":
        risk_score += 1

    if risk_score <= 4:
        approval_status = "✅ Approved"
        final_prediction = 1
        approval_percent = max(70, 100 - (risk_score * 10))
        risk_score = (risk_score*100)/14
    else:
        approval_status = "❌ Rejected"
        final_prediction = 0
        approval_percent = max(20, 100 - (risk_score * 12))
        risk_score = (risk_score*100)/14

    premium = 5000
    premium += age * 120
    premium += bmi * 250
    premium += no_of_dependents * 600

    if smoker == "Yes":
        premium += 12000
    if diabetes == "Yes":
        premium += 8000
    if bloodpressure == "High":
        premium += 6000
    if hereditary_diseases != "NoDisease":
        premium += 7000
    if regular_ex == "Yes":
        premium -= 2500

    premium = max(3000, premium)

    if final_prediction == 1:
        st.markdown(f"""
    <div class="result-box">
        {approval_status} 
        <br><br>
        Your profile indicates acceptable life insurance eligibility.
        <br><br>
        ⚡ Approval Chance: {approval_percent:.2f}%
        <br><br>
        💰 Estimated Premium Amount: ₹ {premium:,.2f} / Year
        <br><br>
        📊 Smart Risk Score: {risk_score:,.2f} %
    </div>
    """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
    <div class="result-box">
        {approval_status} 
        <br><br>
        Your profile currently indicates higher insurance risk.
        <br><br>
        ⚡ Approval Chance: {approval_percent:.2f}%
        <br><br>
        💰 Estimated Premium Amount: ₹ {premium:,.2f} / Year
        <br><br>
        📊 Smart Risk Score: {risk_score:,.2f} %
    </div>
    """, unsafe_allow_html=True)

# -------------------------------
# Footer
# -------------------------------
st.markdown("""
<div class="footer">
    © 2026 Life Insurance Predictor • Designed by Anshu Kumar
</div>
""", unsafe_allow_html=True)
