import streamlit as st
import mysql.connector
import pandas as pd

st.set_page_config(
    page_title="Admin Dashboard",
    # page_icon="🛠"
)

st.markdown("""
<div style="
background:#182848;
padding:20px;
border-radius:20px;
margin-bottom:20px;
text-align:center;
">
<h2 style="color:white;">
Patient Records Management
</h2>
<p style="color:#cbd5e1;">
Read • Update • Delete Patient Records
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* Hide Streamlit Elements */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

[data-testid="stAppDeployButton"] {
    display: none;
}

[data-testid="stToolbar"] {
    display: none;
}

/* Background */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
.main,
.block-container {
    background: linear-gradient(
        135deg,
        #04122d,
        #0b1f4d,
        #102a66
    ) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #02122d;
}

/* Titles */
h1 {
    color: white !important;
    text-align: center;
}

h2, h3 {
    color: white !important;
}

/* Labels */
label {
    color: white !important;
}

/* General Text */
p, span, div {
    color: white !important;
}

/* Input Fields */
.stNumberInput input,
.stTextInput input {
    background-color: #31456b !important;
    color: white !important;
    border: 1px solid #5b7bb2 !important;
    border-radius: 12px !important;
}

/* Dataframe Container */
[data-testid="stDataFrame"] {
    border-radius: 15px;
}

/* Buttons */
.stButton button {
    width: 100%;
    height: 50px;
    border-radius: 12px;
    border: none;
    color: white;
    font-weight: bold;
}

/* Update Button */
div.stButton:nth-of-type(1) button {
    background: #2563eb !important;
}

/* Delete Button */
div.stButton:nth-of-type(2) button {
    background: #dc2626 !important;
}

/* Success Message */
.stSuccess {
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: rgba(255,255,255,0.2);
}

/* Table Styling */
thead tr th {
    background-color: #182848 !important;
    color: white !important;
}

tbody tr td {
    background-color: #0b1f4d !important;
    color: white !important;
}

/* Metric Cards */
[data-testid="metric-container"] {
    background: #182848;
    border-radius: 15px;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)

if "logged_in" not in st.session_state:
    st.error("Please login first")
    st.stop()

if not st.session_state.get("is_admin", False):
    st.error("Access Denied. Admin Only.")
    st.stop()

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="user_registration"
    )

st.title("Admin Dashboard")

conn = get_connection()
cursor = conn.cursor()
st.subheader("Patient Records")

cursor.execute("""
SELECT
    id,
    full_name,
    dob,
    email,
    glucose,
    haemoglobin,
    cholesterol,
    remarks
FROM patient_records
""")

records = cursor.fetchall()

columns = [
    "ID",
    "Full Name",
    "DOB",
    "Email",
    "Glucose",
    "Haemoglobin",
    "Cholesterol",
    "Remarks"
]

df = pd.DataFrame(records, columns=columns)

st.dataframe(df, use_container_width=True)

st.divider()
st.subheader("Update Patient Record")

update_id = st.number_input(
    "Patient ID",
    min_value=1,
    step=1
)

# Fetch existing values
cursor.execute(
    """
    SELECT
        glucose,
        haemoglobin,
        cholesterol
    FROM patient_records
    WHERE id=%s
    """,
    (update_id,)
)

record = cursor.fetchone()
if record:

    st.info(f"Editing Patient ID: {update_id}")

    current_glucose = float(record[0])
    current_haemoglobin = float(record[1])
    current_cholesterol = float(record[2])

    new_glucose = st.number_input(
        "Glucose",
        value=current_glucose,
        step=1.0
    )

    new_haemoglobin = st.number_input(
        "Haemoglobin",
        value=current_haemoglobin,
        step=0.1
    )

    new_cholesterol = st.number_input(
        "Cholesterol",
        value=current_cholesterol,
        step=1.0
    )

    if st.button("Update Record"):

        cursor.execute(
            """
            UPDATE patient_records
            SET
                glucose=%s,
                haemoglobin=%s,
                cholesterol=%s
            WHERE id=%s
            """,
            (
                new_glucose,
                new_haemoglobin,
                new_cholesterol,
                update_id
            )
        )

        conn.commit()

        st.success("Record Updated Successfully")
        st.rerun()

else:

    st.warning("Patient ID not found")

st.subheader("Delete Patient Record")

delete_id = st.number_input(
    "Patient ID To Delete",
    min_value=1,
    step=1,
    key="delete_id"
)

if st.button("Delete Record"):

    cursor.execute(
        """
        DELETE FROM patient_records
        WHERE id=%s
        """,
        (delete_id,)
    )

    conn.commit()

    st.success("Record Deleted Successfully")

cursor.close()
conn.close()

