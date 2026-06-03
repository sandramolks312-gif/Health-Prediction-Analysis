import streamlit as st
import mysql.connector
import joblib
import pandas as pd
from datetime import date
import re
import plotly.express as px

model = joblib.load(r"C:\PRACTICE DS PROJECT\MEDICAL EMERGENCY\health_model.pkl")
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="user_registration"
    )
st.set_page_config(
    page_title="Medical Emergency",
    page_icon="🚑",
    initial_sidebar_state="expanded"
)
# sidebar
with st.sidebar:

    st.page_link("register.py", label="register")
    st.page_link("pages/home.py", label="home")
    st.page_link("pages/login.py", label="login")

    # Admin page only for admin
    if st.session_state.get("is_admin", False):
        st.page_link("pages/admin.py", label="admin")

    if st.button("logout"):
        st.session_state.clear()
        st.switch_page("register.py")
st.markdown("""
<style>

/* Hide auto-generated sidebar nav */
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* ── SIDEBAR BACKGROUND ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #04122d, #0b1f4d) !important;
}

/* ── SIDEBAR LINK LABELS WHITE ── */
[data-testid="stSidebar"] a,
[data-testid="stSidebar"] a p,
[data-testid="stSidebar"] [data-testid="stPageLink"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: white !important;
    font-size: 0.95rem !important;
}

[data-testid="stSidebar"] [data-testid="stPageLink"]:hover p {
    color: #93c5fd !important;
}

/* ── SIDEBAR LOGOUT BUTTON ── */
[data-testid="stSidebar"] .stButton button {
    background: transparent !important;
    border: none !important;
    color: white !important;
    text-align: left !important;
    width: 100% !important;
    padding: 0.5rem 0.75rem !important;
    border-radius: 0.5rem !important;
    box-shadow: none !important;
    font-size: 0.875rem !important;
    font-weight: normal !important;
    justify-content: flex-start !important;
    display: flex !important;
}

[data-testid="stSidebar"] .stButton button:hover {
    background-color: rgba(255,255,255,0.1) !important;
    color: white !important;
}

/* ── FULL PAGE BACKGROUND ── */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
.main,
.block-container {
    background-color: #04122d !important;
}

/* ── HEADINGS ── */
h1 {
    color: white !important;
    text-align: center;
    font-weight: bold;
}

h2, h3 {
    color: white !important;
}

/* ── ALL TEXT ── */
p, span, div, label, li {
    color: white !important;
}

/* ── FORM CARD ── */
[data-testid="stForm"] {
    background: #182848 !important;
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #304878;
}

/* ── INPUT BOXES ── */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: #31456b !important;
    color: white !important;
    border: 1px solid #5b7bb2 !important;
}

/* ── NUMBER INPUT +/- BUTTONS ── */
.stNumberInput button {
    background-color: #31456b !important;
    color: white !important;
    border: 1px solid #5b7bb2 !important;
}

/* ── PREDICT BUTTON FIX ── */
div.stFormSubmitButton > button,
div.stFormSubmitButton > button:focus,
div.stFormSubmitButton > button:active {
    background-color: #2563eb !important;
    color: white !important;
    border-radius: 12px !important;
    border: none !important;
    font-weight: 600 !important;
    width: 100% !important;
    padding: 0.6rem 1.2rem !important;
    font-size: 1rem !important;
}

div.stFormSubmitButton > button:hover {
    background-color: #1d4ed8 !important;
    color: white !important;
    border: none !important;
}

/* ── CALENDAR / DATE PICKER FIX ── */
[data-baseweb="calendar"] {
    background-color: #182848 !important;
    border-radius: 12px !important;
    border: 1px solid #304878 !important;
}

[data-baseweb="calendar"] * {
    color: white !important;
    background-color: transparent !important;
}

[data-baseweb="calendar"] button {
    color: white !important;
    background-color: transparent !important;
}

[data-baseweb="calendar"] button:hover {
    background-color: rgba(255,255,255,0.15) !important;
    color: white !important;
    border-radius: 50% !important;
}

[data-baseweb="calendar"] [aria-selected="true"] button {
    background-color: #2563eb !important;
    color: white !important;
    border-radius: 50% !important;
}

[data-baseweb="calendar"] [data-testid="calendar-header"] *,
[data-baseweb="select"] * {
    color: white !important;
    background-color: #182848 !important;
}

[data-baseweb="popover"] [data-baseweb="menu"] {
    background-color: #182848 !important;
}

[data-baseweb="popover"] [data-baseweb="menu"] * {
    color: white !important;
}

[data-baseweb="popover"] [data-baseweb="menu"] li:hover {
    background-color: #2563eb !important;
}

/* ── METRIC CARD ── */
[data-testid="metric-container"] {
    background: #182848 !important;
    border-radius: 15px;
    padding: 15px;
}

[data-testid="metric-container"] * {
    color: white !important;
}

/* ── INFO / ALERT BOXES ── */
.stInfo {
    background-color: #182848 !important;
    color: white !important;
}

.stAlert {
    color: white !important;
}

/* ── PLOTLY CHART ── */
.js-plotly-plot .plotly text {
    fill: white !important;
}

/* ── REMOVE TOP WHITE STRIP ── */
header {
    background: transparent !important;
}

section.main {
    background-color: #04122d !important;
}

</style>
""", unsafe_allow_html=True)
if "logged_in" not in st.session_state:
    st.error("Please login first.")
    st.stop()
st.title("Health Prediction System")

st.markdown("""
<div style="
background:#1e293b;
padding:20px;
border-radius:20px;
box-shadow:0px 4px 15px rgba(0,0,0,0.3);
margin-top:10px;
">
<h3 style="color:white;">📋 Health Report</h3>
</div>
""", unsafe_allow_html=True)

with st.form("health_form"):

    full_name = st.text_input("Full Name")
    dob = st.date_input(
        "Date of Birth",
        value=date(2000, 1, 1),
        min_value=date(1900, 1, 1),
        max_value=date.today()
    )

    email       = st.text_input("Email Address")
    glucose     = st.number_input("Glucose (mg/dL)",    min_value=0.0, max_value=1000.0, step=1.0)
    haemoglobin = st.number_input("Haemoglobin (g/dL)", min_value=0.0, max_value=30.0,   step=0.1)
    cholesterol = st.number_input("Cholesterol (mg/dL)", min_value=0.0, max_value=1000.0, step=1.0)

    submit = st.form_submit_button("Predict Health Condition")

if submit:

    if not full_name.strip():
        st.error("Full Name is required.")
        st.stop()

    elif not re.fullmatch(r"[A-Za-z ]{2,50}", full_name.strip()):
        st.error("Full Name must contain only letters and spaces.")
        st.stop()

    if dob > date.today():
        st.error("Date of Birth cannot be a future date.")
        st.stop()

    if not re.fullmatch(r'^[a-z]+[a-z0-9]*@gmail\.com$', email.strip()):
        st.error("Email must be a valid Gmail address (example: sandramolks312@gmail.com)")
        st.stop()

    if glucose <= 0:
        st.error("Glucose must be greater than 0.")
        st.stop()

    if haemoglobin <= 0:
        st.error("Haemoglobin must be greater than 0.")
        st.stop()

    if cholesterol <= 0:
        st.error("Cholesterol must be greater than 0.")
        st.stop()

    if glucose > 1000:
        st.error("Please enter a realistic glucose value.")
        st.stop()

    if haemoglobin > 30:
        st.error("Please enter a realistic haemoglobin value.")
        st.stop()

    if cholesterol > 1000:
        st.error("Please enter a realistic cholesterol value.")
        st.stop()

    input_data   = [[glucose, haemoglobin, cholesterol]]
    prediction   = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]
    confidence   = max(probabilities) * 100

    if prediction == "Diabetes Risk":
        summary = (
            f"Your glucose level is {glucose:.1f} mg/dL.<br><br>"
            f"A possible diabetes risk with {confidence:.1f}% confidence.<br><br>"
            "Early lifestyle intervention and medical consultation may help reduce future complications."
        )
    elif prediction == "Anaemia Risk":
        summary = (
            "Your haemoglobin level appears below the normal range.<br><br>"
            "There is a possible anaemia risk."
        )
    elif prediction == "High Cholesterol Risk":
        summary = (
            "Your cholesterol level appears elevated.<br><br>"
            "This may increase cardiovascular disease risk."
        )
    elif prediction == "High Risk":
        summary = (
            "Multiple health parameters are outside normal ranges.<br><br>"
            "Further medical evaluation is recommended."
        )
    else:
        summary = "Current health parameters appear within normal limits."

    recommendations = []

    if glucose > 126:
        recommendations.append("Monitor blood sugar regularly.")
    if cholesterol > 200:
        recommendations.append("Reduce processed and fatty foods.")
    if haemoglobin < 12:
        recommendations.append("Increase iron-rich foods.")

    recommendations.append("Maintain regular physical activity.")
    recommendations.append("Consult a healthcare professional.")

    remarks = (
        f"Prediction: {prediction}\n"
        f"Confidence: {confidence:.1f}%\n"
        f"Summary: {summary.replace('<br><br>', ' | ').replace('<br>', ' ')}"
    )

    try:
        conn   = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO patient_records
        (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks))

        conn.commit()

        st.markdown(f"""
        <div style="
        background:#182848;
        padding:20px;
        border-radius:20px;
        margin-top:20px;
        margin-bottom:20px;
        border-left:5px solid #3b82f6;
        ">
        <h3 style="color:white;">AI Prediction</h3>
        <h1 style="color:#60a5fa;">{prediction}</h1>
        <p style="color:white;">Confidence: {confidence:.1f}%</p>
        </div>
        """, unsafe_allow_html=True)

        st.subheader("Report")

        st.markdown(f"""
        <div style="
        background:#182848;
        padding:20px;
        border-radius:15px;
        color:white;
        margin-bottom:20px;
        line-height:1.8;
        ">
        <p style="color:white; margin:0;">{summary}</p>
        </div>
        """, unsafe_allow_html=True)

        st.subheader("Recommendations")

        for rec in recommendations:
            st.write(f"• {rec}")

        prob_df = pd.DataFrame({
            "Condition":       model.classes_,
            "Probability (%)": probabilities * 100
        })

        st.subheader("Risk Probability Visualization")

        fig = px.bar(prob_df, x="Condition", y="Probability (%)", text="Probability (%)")

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.1)",
            font=dict(color="white"),
            xaxis_title="Health Condition",
            yaxis_title="Probability (%)"
        )

        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        cursor.close()
        conn.close()

    except Exception as e:
        st.error(str(e))