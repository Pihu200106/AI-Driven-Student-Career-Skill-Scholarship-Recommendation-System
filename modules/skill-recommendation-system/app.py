import streamlit as st
import sys
import pandas as pd

sys.path.append("src")

from skill_intelligence_engine import generate_learning_plan

st.set_page_config(
    page_title="AI Skill Intelligence",
    layout="wide",
    page_icon="🧠"
)

# ---------------- GLOBAL STYLE ---------------- #

st.markdown("""
<style>

.stApp{
background: radial-gradient(circle at top,#0f172a,#020617);
color:white;
font-family: "Inter", sans-serif;
}

/* HERO */

.hero{
text-align:center;
padding:60px 0;
}

.hero-title{
font-size:52px;
font-weight:800;
letter-spacing:-1px;
}

.hero-sub{
font-size:18px;
color:#94a3b8;
margin-top:10px;
}

/* INPUT PANEL */

.input-panel{
background:rgba(255,255,255,0.04);
padding:40px;
border-radius:20px;
border:1px solid rgba(255,255,255,0.08);
margin-top:20px;
}

/* CARD */

.skill-card{
background:rgba(255,255,255,0.05);
padding:22px;
border-radius:16px;
border:1px solid rgba(255,255,255,0.08);
margin-bottom:15px;
transition:0.3s;
}

.skill-card:hover{
transform:scale(1.02);
border:1px solid #38bdf8;
box-shadow:0px 10px 30px rgba(56,189,248,0.2);
}

/* COURSE CARD */

.course{
background:#0f172a;
padding:18px;
border-radius:14px;
border:1px solid rgba(255,255,255,0.08);
}

.metric-box{
text-align:center;
padding:20px;
border-radius:14px;
background:rgba(255,255,255,0.05);
}

</style>
""", unsafe_allow_html=True)

# ---------------- HERO ---------------- #

st.markdown("""
<div class='hero'>
<div class='hero-title'>AI Skill Intelligence</div>
<div class='hero-sub'>
Generate a personalized learning roadmap powered by AI
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUT PANEL ---------------- #

st.markdown("<div class='input-panel'>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    career = st.selectbox(
        "Target Career",
        [
            "AI Engineer",
            "Data Scientist",
            "Machine Learning Engineer",
            "Software Engineer",
            "Data Analyst",
            "Cybersecurity Analyst",
            "Cloud Engineer"
        ]
    )

with col2:

    skills_input = st.text_input(
        "Your Current Skills",
        placeholder="Python, SQL, Excel"
    )

generate = st.button("Generate Learning Plan")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- GENERATE PLAN ---------------- #

if generate:

    if skills_input:

        user_skills = [s.strip() for s in skills_input.split(",")]

        result = generate_learning_plan(career, user_skills)

        roadmap = result["roadmap"]
        courses = result["courses"]
        certifications = result["certifications"]
        exams = result["exams"]

        df = pd.DataFrame(roadmap)

        total_weeks = df["weeks"].sum()

        st.write("")
        st.write("")

        # ---------------- METRICS ---------------- #

        m1, m2, m3 = st.columns(3)

        with m1:
            st.markdown("<div class='metric-box'>", unsafe_allow_html=True)
            st.metric("Total Skills", len(roadmap))
            st.markdown("</div>", unsafe_allow_html=True)

        with m2:
            st.markdown("<div class='metric-box'>", unsafe_allow_html=True)
            st.metric("Learning Time", f"{total_weeks} weeks")
            st.markdown("</div>", unsafe_allow_html=True)

        with m3:
            st.markdown("<div class='metric-box'>", unsafe_allow_html=True)
            st.metric("Courses", len(courses))
            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")
        st.write("")

        # ---------------- ROADMAP ---------------- #

        st.subheader("Skill Roadmap")

        for item in roadmap:

            st.markdown(
                f"""
                <div class='skill-card'>

                <h4>{item['skill']}</h4>

                Difficulty: {item['difficulty']}  
                Estimated Time: {item['weeks']} weeks

                </div>
                """,
                unsafe_allow_html=True
            )

        # ---------------- COURSES ---------------- #

        st.write("")
        st.subheader("Recommended Courses")

        cols = st.columns(2)

        for i, course in enumerate(courses):

            with cols[i % 2]:

                st.markdown(
                    f"""
                    <div class='course'>

                    <b>{course['skill']}</b><br>
                    {course['course']}<br>
                    <span style='color:#38bdf8'>{course['platform']}</span>

                    </div>
                    """,
                    unsafe_allow_html=True
                )

        # ---------------- CERTIFICATIONS ---------------- #

        st.write("")
        st.subheader("Certifications")

        for cert in certifications:
            st.write("🏆", cert)

        # ---------------- EXAMS ---------------- #

        st.write("")
        st.subheader("Relevant Exams")

        for exam in exams:
            st.write("📝", exam)

    else:

        st.warning("Enter your skills first.")