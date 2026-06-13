import streamlit as st
import re
import plotly.express as px

from modules.resume_rewriter import rewrite_resume
from modules.resume_parser import extract_text
from modules.ats_score import get_ats_score
from modules.skill_gap import analyze_gap

from database.database import (
    create_table,
    add_application,
    get_applications,
    get_status_counts
)

# -----------------------------
# Page Config
# -----------------------------

st.set_page_config(
    page_title="JobPilot AI",
    page_icon="🚀",
    layout="wide"
)

create_table()

# -----------------------------
# Header
# -----------------------------

st.title("🚀 JobPilot AI")
st.subheader("Autonomous Job Application Tracker")

# -----------------------------
# Resume Upload
# -----------------------------

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

resume_text = ""

if uploaded_file:
    resume_text = extract_text(uploaded_file)

    st.success("✅ Resume Uploaded Successfully")

    with st.expander("View Extracted Resume Text"):
        st.text_area(
            "Resume Content",
            resume_text,
            height=300
        )

# -----------------------------
# Job Description
# -----------------------------

st.markdown("---")

st.subheader("📄 Job Description")

jd = st.text_area(
    "Paste the Job Description",
    height=200
)

# -----------------------------
# ATS + Skill Gap
# -----------------------------

col1, col2 = st.columns(2)

with col1:

    if st.button("📊 Analyze Resume"):

        if not uploaded_file:
            st.error("Please upload a resume first.")

        elif not jd.strip():
            st.error("Please paste a Job Description.")

        else:

            with st.spinner("Analyzing Resume..."):

                result = get_ats_score(
                    resume_text,
                    jd
                )

                st.subheader("ATS Analysis")

                match = re.search(
                    r'ATS Score:\s*(\d+)',
                    result
                )

                if match:

                    score = int(
                        match.group(1)
                    )

                    st.metric(
                        "ATS Score",
                        f"{score}/100"
                    )

                st.markdown(result)

with col2:

    if st.button("🎯 Skill Gap Analysis"):

        if not uploaded_file:
            st.error("Please upload a resume first.")

        elif not jd.strip():
            st.error("Please paste a Job Description.")

        else:

            with st.spinner("Finding Skill Gaps..."):

                result = analyze_gap(
                    resume_text,
                    jd
                )

                st.subheader(
                    "Skill Gap Report"
                )

                st.markdown(result)

st.markdown("---")

st.header("✨ AI Resume Rewriter")
if st.button("✨ Rewrite Resume"):

    if not uploaded_file:
        st.error(
            "Please upload a resume first."
        )

    elif not jd.strip():
        st.error(
            "Please paste a Job Description."
        )

    else:

        with st.spinner(
            "Rewriting Resume..."
        ):

            rewritten_resume = rewrite_resume(
                resume_text,
                jd
            )

            st.subheader(
                "Optimized Resume"
            )

            st.text_area(
                "AI Generated Resume",
                rewritten_resume,
                height=500
            )
            st.download_button(
            "📥 Download Optimized Resume",
            rewritten_resume,
            file_name="optimized_resume.txt"
            )

# -----------------------------
# Application Tracker
# -----------------------------

st.markdown("---")

st.header("📂 Application Tracker")

company = st.text_input(
    "Company Name"
)

role = st.text_input(
    "Role"
)

status = st.selectbox(
    "Application Status",
    [
        "Applied",
        "Assessment",
        "Interview",
        "Rejected",
        "Offer"
    ]
)

if st.button("Save Application"):

    if company and role:

        add_application(
            company,
            role,
            status,
            0
        )

        st.success(
            "Application Saved!"
        )

    else:

        st.error(
            "Please enter Company and Role."
        )

# -----------------------------
# Applications Table
# -----------------------------

st.subheader(
    "Tracked Applications"
)

df = get_applications()

st.dataframe(
    df,
    use_container_width=True
)

# -----------------------------
# Analytics Dashboard
# -----------------------------

st.markdown("---")

st.header("📊 Analytics Dashboard")

st.metric(
    "Total Applications",
    len(df)
)

status_data = get_status_counts()

status_counts = dict(status_data)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Applied",
        status_counts.get(
            "Applied",
            0
        )
    )

with col2:
    st.metric(
        "Interview",
        status_counts.get(
            "Interview",
            0
        )
    )

with col3:
    st.metric(
        "Rejected",
        status_counts.get(
            "Rejected",
            0
        )
    )

with col4:
    st.metric(
        "Offer",
        status_counts.get(
            "Offer",
            0
        )
    )
with col4:
    st.metric(
        "Offer",
        status_counts.get(
            "Offer",
            0
        )
    )
if len(status_data) > 0:

    chart_df = df.groupby(
        "status"
    ).size().reset_index(
        name="count"
    )

    fig = px.pie(
        chart_df,
        names="status",
        values="count",
        title="Application Status Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )