import streamlit as st
import mysql.connector
import bcrypt
import re

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="user_registration"
    )

st.set_page_config(
    page_title="User Registration",
    page_icon="📝",
    layout="centered"
)

st.markdown("""
<style>

/* ── HIDE AUTO SIDEBAR NAV ── */
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* ── SIDEBAR BACKGROUND ── */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #04122d,
        #0b1f4d
    ) !important;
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
    font-weight: 500 !important;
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
    height: auto !important;
}

[data-testid="stSidebar"] .stButton button:hover {
    background-color: rgba(255,255,255,0.1) !important;
    color: white !important;
}

/* ── BACKGROUND IMAGE ── */
.stApp {
    background-image: url("https://images.unsplash.com/photo-1516321318423-f06f85e504b3?q=80&w=1920");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* ── MAIN CONTAINER ── */
.block-container {
    max-width: 500px;
    padding-top: 3rem;
}

/* ── GLASSMORPHISM FORM CARD ── */
[data-testid="stForm"] {
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);
    padding: 35px;
    border-radius: 25px;
    border: 1px solid rgba(255,255,255,0.25);
    box-shadow: 0px 8px 32px rgba(0,0,0,0.35);
    animation: slideUp 0.8s ease-in-out;
}

/* ── TITLE ── */
.title {
    text-align: center;
    color: white;
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 25px;
    text-shadow: 2px 2px 10px rgba(0,0,0,0.5);
    animation: fadeIn 1s ease-in-out;
}

/* ── LABELS ── */
label {
    color: white !important;
    font-weight: 600 !important;
}

/* ── INPUT FIELDS ── */
.stTextInput input {
    border-radius: 15px !important;
    border: none !important;
    padding: 14px !important;
    font-size: 15px !important;
    background-color: rgba(255,255,255,0.9) !important;
    color: #1a1a2e !important;
}

/* ── REGISTER BUTTON ── */
div.stFormSubmitButton > button,
div.stFormSubmitButton > button:focus,
div.stFormSubmitButton > button:active {
    width: 100% !important;
    height: 55px !important;
    border-radius: 15px !important;
    border: none !important;
    background: linear-gradient(135deg, #6a11cb, #2575fc) !important;
    color: white !important;
    font-size: 18px !important;
    font-weight: bold !important;
    transition: all 0.3s ease !important;
    margin-top: 10px !important;
}

div.stFormSubmitButton > button:hover {
    transform: translateY(-4px) !important;
    box-shadow: 0px 10px 25px rgba(0,0,0,0.35) !important;
}

/* ── DIVIDER LINE INSIDE CARD ── */
.card-divider {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.3);
    margin: 18px 0 16px 0;
}

/* ── "ALREADY HAVE AN ACCOUNT" TEXT ── */
.already-text {
    text-align: center;
    color: white !important;
    font-size: 0.95rem;
    margin-bottom: 10px;
    text-shadow: 1px 1px 4px rgba(0,0,0,0.4);
}

/* ── LOGIN BUTTON INSIDE CARD ── */
.login-btn-wrap .stButton button {
    width: 100% !important;
    height: 48px !important;
    border-radius: 15px !important;
    border: 2px solid rgba(255,255,255,0.6) !important;
    background: rgba(255,255,255,0.15) !important;
    color: white !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    backdrop-filter: blur(5px) !important;
    transition: all 0.3s ease !important;
}

.login-btn-wrap .stButton button:hover {
    background: rgba(255,255,255,0.3) !important;
    color: white !important;
    transform: translateY(-2px) !important;
}

/* ── SUCCESS / ERROR ── */
.stSuccess { border-radius: 15px; }
.stAlert   { border-radius: 15px; }

/* ── ANIMATIONS ── */
@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}

@keyframes slideUp {
    from { opacity: 0; transform: translateY(40px); }
    to   { opacity: 1; transform: translateY(0px);  }
}

</style>
""", unsafe_allow_html=True)

# ── Sidebar ──
with st.sidebar:
    st.page_link("register.py",    label="register")
    st.page_link("pages/home.py",  label="home")
    st.page_link("pages/login.py", label="login")

# ── Title ──
st.markdown(
    "<h1 class='title'>Create Account</h1>",
    unsafe_allow_html=True
)

# ── Registration Form ──
with st.form("register_form"):

    full_name        = st.text_input("Full Name")
    email            = st.text_input("Email Address")
    username         = st.text_input("Username")
    password         = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    submit = st.form_submit_button("Register")

    # "Already have an account?" inside the card
    st.markdown("<hr class='card-divider'>", unsafe_allow_html=True)
    st.markdown(
        "<p class='already-text'>Already have an account?</p>",
        unsafe_allow_html=True
    )

    st.markdown("<div class='login-btn-wrap'>", unsafe_allow_html=True)
    login_clicked = st.form_submit_button("🔐 Login")
    st.markdown("</div>", unsafe_allow_html=True)

# Navigate to login if Login button clicked
if login_clicked:
    st.switch_page("pages/login.py")

# ── Validation & Database Insert ──
if submit:

    if not all([full_name, email, username, password, confirm_password]):
        st.error("Please fill all fields.")

    elif not re.fullmatch(r"[A-Za-z ]{2,50}", full_name.strip()):
        st.error("Name must contain only letters and spaces (2-50 characters).")

    elif not re.fullmatch(r'^[a-z]+[a-z0-9]*@gmail\.com$', email.strip()):
        st.error("Email must be a valid Gmail address (example: sandramolks3@gmail.com)")

    elif not re.fullmatch(r"[A-Za-z0-9_]{4,20}", username):
        st.error("Username must be 4-20 characters: letters, numbers, underscores only.")

    elif not re.fullmatch(
        r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$",
        password
    ):
        st.error(
            "Password must be 8+ chars with uppercase, lowercase, number & special character (@$!%*#?&)."
        )

    elif password != confirm_password:
        st.error("Passwords do not match.")

    else:
        try:
            conn   = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                "SELECT email FROM users WHERE email=%s", (email,)
            )
            if cursor.fetchone():
                st.warning("Account already exists. Please login.")
                st.stop()

            cursor.execute(
                "SELECT username FROM users WHERE username=%s", (username,)
            )
            if cursor.fetchone():
                st.warning("Username already taken. Please choose another.")
                st.stop()

            hashed_password = bcrypt.hashpw(
                password.encode("utf-8"), bcrypt.gensalt()
            ).decode("utf-8")

            cursor.execute(
                """INSERT INTO users (full_name, email, username, password)
                   VALUES (%s, %s, %s, %s)""",
                (full_name.strip(), email.strip(), username.strip(), hashed_password)
            )
            conn.commit()

            # ── AUTO REDIRECT TO LOGIN AFTER SUCCESSFUL REGISTRATION ──
            st.success("Registration Successful! Redirecting to login...")
            st.switch_page("pages/login.py")

        except mysql.connector.Error as err:
            st.error(f"Database Error: {err}")

        except Exception as e:
            st.error(f"Error: {e}")

        finally:
            try:
                cursor.close()
                conn.close()
            except:
                pass