import streamlit as st
import mysql.connector
import bcrypt

st.set_page_config(
    page_title="Login",
    page_icon="🔐"
)
st.markdown("""
<style>

/* Hide auto-generated sidebar nav (removes duplicate links) */
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* Hide Streamlit Elements */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
[data-testid="stAppDeployButton"] {display:none;}
[data-testid="stToolbar"] {display:none;}

/* Main Background */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background: linear-gradient(
        135deg,
        #04122d,
        #0b1f4d,
        #102a66
    );
}

/* Sidebar Background */
[data-testid="stSidebar"] {
    background: #02122d !important;
}

/* ── SIDEBAR LINKS WHITE FIX ── */
[data-testid="stSidebar"] a {
    color: white !important;
}

[data-testid="stSidebar"] a p {
    color: white !important;
    font-size: 0.95rem !important;
    font-weight: 500 !important;
}

[data-testid="stSidebar"] [data-testid="stPageLink"] p {
    color: white !important;
}

[data-testid="stSidebar"] [data-testid="stPageLink"]:hover p {
    color: #93c5fd !important;
}

[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: white !important;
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
    height: auto !important;
}

[data-testid="stSidebar"] .stButton button:hover {
    background-color: rgba(255,255,255,0.1) !important;
    color: white !important;
}

/* Title */
h1 {
    color: white !important;
    text-align: center;
    margin-bottom: 30px;
}

/* Labels */
label {
    color: white !important;
    font-weight: 600 !important;
}

/* Inputs */
.stTextInput input {
    background-color: #31456b !important;
    color: white !important;
    border: 1px solid #5b7bb2 !important;
    border-radius: 12px !important;
}

/* Password Field */
.stTextInput input[type="password"] {
    color: white !important;
}

/* ── LOGIN BUTTON - main area only ── */
.main .stButton button,
section[data-testid="stMain"] .stButton button {
    width: 100%;
    height: 50px;
    border-radius: 12px;
    background: linear-gradient(
        90deg,
        #2563eb,
        #3b82f6
    ) !important;
    color: white !important;
    border: none !important;
    font-size: 18px;
    font-weight: bold;
}

.main .stButton button:hover,
section[data-testid="stMain"] .stButton button:hover {
    background: linear-gradient(
        90deg,
        #1d4ed8,
        #2563eb
    ) !important;
    color: white !important;
}

/* Messages */
.stSuccess,
.stError {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="user_registration"
    )
with st.sidebar:
    st.page_link("register.py", label="register")
    st.page_link("pages/home.py", label="home")
    st.page_link("pages/login.py", label="login")

    if st.button("logout"):
        st.session_state.clear()
        st.switch_page("register.py")

# login
st.title("Login")
email = st.text_input("Email")
password = st.text_input("Password", type="password")
if st.button("Login"):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password FROM users WHERE email=%s",
            (email,)
        )

        user = cursor.fetchone()

        if user:

            stored_password = user[0]

            if bcrypt.checkpw(
                password.encode("utf-8"),
                stored_password.encode("utf-8")
            ):

                st.success("Login Successful!")

                st.session_state["logged_in"] = True
                st.session_state["email"] = email

                # Admin Check
                if email == "admin123@gmail.com":
                    st.session_state["is_admin"] = True
                else:
                    st.session_state["is_admin"] = False

                st.switch_page("pages/home.py")

            else:
                st.error("Incorrect Password")

        else:
            st.error("Account not found")

        cursor.close()
        conn.close()

    except Exception as e:
        st.error(str(e))