import streamlit as st
from chatbot.career_chatbot import run_chatbot

st.set_page_config(
    page_title="AI Student Support Platform",
    layout="wide",
    page_icon="🎓"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#020617,#0f172a,#1e293b);
    color:white;
}

.main-title{
    font-size:48px;
    font-weight:700;
    text-align:center;
    margin-bottom:10px;
}

.subtitle{
    text-align:center;
    font-size:18px;
    color:#cbd5f5;
    margin-bottom:40px;
}

.feature-card{
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    border-radius:20px;
    padding:30px;
    text-align:center;
    transition:0.3s;
    border:1px solid rgba(255,255,255,0.1);
}

.feature-card:hover{
    transform:translateY(-6px);
    border:1px solid #38bdf8;
    box-shadow:0px 10px 30px rgba(56,189,248,0.25);
}

.feature-title{
    font-size:22px;
    font-weight:600;
}

.feature-desc{
    font-size:14px;
    color:#cbd5e1;
}

.stSidebar{
    background:#020617;
}

            /* Chatbot assistant reply color */

[data-testid="stChatMessage"] {
    color: white !important;
}

[data-testid="stChatMessage"] p {
    color: white !important;
}

[data-testid="stChatMessage"] span {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown(
    "<div class='main-title'>AI Student Support Platform</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Your intelligent companion for careers, skills, scholarships and opportunities.</div>",
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------

st.sidebar.title("Navigate")

menu = st.sidebar.selectbox(
    "",
    [
        "AI Career Chatbot",
        "Career Guidance",
        "Skill Recommendation",
        "Scholarship Recommendation",
        "Email Automation"
    ]
)

# ---------------- CHATBOT ----------------

if menu == "AI Career Chatbot":
    run_chatbot()

# ---------------- CAREER GUIDANCE ----------------

elif menu == "Career Guidance":

    st.markdown("## 🧭 Career Guidance")

    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-title">Personalized Career Guidance</div>
            <div class="feature-desc">
            Discover career paths tailored to your interests, education and goals.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.link_button(
        "🚀 Launch Career Guidance",
        "http://localhost:8502"
    )

# ---------------- SKILL RECOMMENDATION ----------------

elif menu == "Skill Recommendation":

    st.markdown("## 🧠 Skill Recommendation Engine")

    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-title">AI Skill Intelligence</div>
            <div class="feature-desc">
            Identify high-demand skills and build your future-ready skillset.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.link_button(
        "🚀 Open Skill Recommendation",
        "http://localhost:8503"
    )

# ---------------- SCHOLARSHIP ----------------

elif menu == "Scholarship Recommendation":

    st.markdown("## 🎓 Scholarship Finder")

    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-title">Discover Scholarships</div>
            <div class="feature-desc">
            Find government and private scholarships tailored to your profile.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.link_button(
        "🚀 Explore Scholarships",
        "http://localhost:8504"
    )

# ---------------- EMAIL AUTOMATION ----------------

elif menu == "Email Automation":

    st.markdown("## 📧 Cold Email Generator")

    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-title">Professional Email Automation</div>
            <div class="feature-desc">
            Generate impactful internship, networking and job emails instantly.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.link_button(
        "🚀 Generate Cold Email",
        "http://localhost:3000"
    )