import streamlit as st
import sqlite3
import database

from auth import register_user, login_user
from assessment import questions, calculate_scores
from career_engine import recommend_all_careers
from chatbot import chatbot_response

st.set_page_config(page_title="AI Career Guidance", layout="wide")

# ---------------- STYLE ---------------- #

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#0f172a,#1e3a8a);
color:white;
}

label{
color:white !important;
font-weight:500;
}

.stButton>button{
background:#2563eb;
color:white;
border:none;
border-radius:8px;
height:42px;
font-weight:600;
}

.stButton>button:hover{
background:#1d4ed8;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ---------------- #

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.profile = None
    st.session_state.careers = None
    st.session_state.career_db = None

# ---------------- HEADER ---------------- #

st.title("🎓 AI Career Guidance System")
st.caption("Discover careers based on your interests and personality.")

# ---------------- MENU ---------------- #

menu = ["Login", "Signup"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------------- SIGNUP ---------------- #

if choice == "Signup":

    st.subheader("Create Account")

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Signup"):
        if register_user(user, pwd):
            st.success("Account created! Please login.")
        else:
            st.error("Username already exists.")

# ---------------- LOGIN ---------------- #

if choice == "Login":

    st.subheader("Login")

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if login_user(user, pwd):
            st.session_state.logged_in = True
            st.session_state.username = user
            st.success("Welcome!")
            st.rerun()
        else:
            st.error("Invalid credentials")

# ---------------- MAIN APP ---------------- #

if st.session_state.logged_in:

    st.sidebar.success(f"Logged in as {st.session_state.username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    # ===== ASSESSMENT =====

    st.header("🧠 Career Assessment")

    st.write("Rate the following statements from **1 (low)** to **5 (high)**")

    answers = []

    for q in questions:
        ans = st.slider(q["question"], 1, 5)
        answers.append(ans)

    if st.button("Submit Assessment"):

        scores = calculate_scores(answers)

        st.session_state.profile = scores

        careers, database_data = recommend_all_careers(scores)

        st.session_state.careers = careers
        st.session_state.career_db = database_data

        st.success("Assessment Completed!")

    # ===== CAREER RESULTS =====

    if st.session_state.careers:

        st.header("🎯 Recommended Careers")

        for career in st.session_state.careers:

            data = st.session_state.career_db[career]

            st.subheader(career)

            st.write("**Key Skills:**")
            st.write(", ".join(data["skills"]))

            st.write("**Career Roadmap:**")

            for step in data["roadmap"]:
                st.write("➡", step)

            st.divider()

    # ===== CHATBOT =====

    if st.session_state.profile:

        st.header("🤖 Career Mentor Chatbot")

        user_q = st.text_input("Ask your mentor")

        if user_q:

            career = st.session_state.careers[0]

            reply = chatbot_response(
                st.session_state.profile,
                career,
                user_q
            )

            st.success(reply)