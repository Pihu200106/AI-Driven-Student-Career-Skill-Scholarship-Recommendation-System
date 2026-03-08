import streamlit as st
import pandas as pd
from src.recommendation_engine import recommend_scholarships

st.set_page_config(
    page_title="Scholarship AI",
    layout="wide",
    page_icon="🎓"
)

# ---------------- STYLE ---------------- #

st.markdown("""
<style>

/* App background */

.stApp{
background: linear-gradient(135deg,#0f172a,#1e40af);
color:white;
}

/* Input labels */

label{
color:white !important;
font-weight:500;
}

/* Cards */

.card{
background:white;
padding:20px;
border-radius:12px;
box-shadow:0 4px 12px rgba(0,0,0,0.15);
color:#111827;
margin-bottom:20px;
}

/* Metrics */

.metric-box{
background:white;
padding:15px;
border-radius:10px;
text-align:center;
color:#111827;
}

/* Buttons */

.stButton>button{
background:#2563eb;
color:white;
border:none;
border-radius:8px;
height:45px;
font-weight:600;
}

.stButton>button:hover{
background:#1d4ed8;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.title("🎓 AI Scholarship Finder")
st.write("Find scholarships that match your academic profile.")

st.divider()

# ---------------- PROFILE ---------------- #

st.subheader("Student Profile")

col1, col2, col3, col4 = st.columns(4)

with col1:
    age = st.number_input("Age", 15, 40)

with col2:
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])

with col3:
    category = st.selectbox(
        "Category",
        ["General", "OBC", "SC", "ST", "Minority"]
    )

with col4:
    course = st.selectbox(
        "Course",
        [
            "School",
            "Diploma",
            "Undergraduate",
            "Postgraduate",
            "Engineering",
            "Medical"
        ]
    )

col5, col6 = st.columns(2)

with col5:
    income = st.number_input("Family Income (₹)")

with col6:
    keyword = st.text_input("Search keyword")

search = st.button("🔎 Find Scholarships", use_container_width=True)

# ---------------- RESULTS ---------------- #

if search:

    results = recommend_scholarships(gender, keyword)

    st.divider()

    if results.empty:
        st.warning("No scholarships found.")
        st.stop()

    # ---------- METRICS ---------- #

    results["amount"] = pd.to_numeric(results["amount"], errors="coerce")
    total_amount = results["amount"].sum()

    m1, m2 = st.columns(2)

    with m1:
        st.markdown("<div class='metric-box'>", unsafe_allow_html=True)
        st.metric("Scholarships Found", len(results))
        st.markdown("</div>", unsafe_allow_html=True)

    with m2:
        st.markdown("<div class='metric-box'>", unsafe_allow_html=True)
        st.metric("Total Funding", f"₹ {int(total_amount):,}")
        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")
    st.subheader("Available Scholarships")

    # ---------- GRID CARDS ---------- #

    cols = st.columns(2)

    for i, (_, row) in enumerate(results.iterrows()):

        with cols[i % 2]:

            st.markdown("<div class='card'>", unsafe_allow_html=True)

            st.markdown(f"### {row['scholarship_name']}")

            c1, c2 = st.columns(2)

            c1.write("🏢 Provider")
            c1.write(row["provider"])

            c2.write("💰 Amount")
            c2.write(f"₹ {row['amount']}")

            st.write("👤 Gender Eligibility")
            st.write(row["gender"])

            st.write("📋 Eligibility")
            st.write(row["eligibility"])

            st.markdown("</div>", unsafe_allow_html=True)