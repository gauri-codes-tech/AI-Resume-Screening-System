import streamlit as st
import plotly.express as px
import pandas as pd
import os

from resume_parser.parser import extract_text
from utils.skill_extractor import extract_skills
from utils.ai_matcher import analyze_resume_with_ai
from utils.resume_validator import is_resume

from database.database import (
    create_database,
    save_candidate,
    get_candidates
)

from reports.report_generator import generate_report


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="🤖",
    layout="wide"
)


# ---------------- DATABASE ----------------

os.makedirs("data", exist_ok=True)
create_database()


# ---------------- SESSION STATE ----------------

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "semantic_score" not in st.session_state:
    st.session_state.semantic_score = 0

if "skill_score" not in st.session_state:
    st.session_state.skill_score = None

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "detected_domain" not in st.session_state:
    st.session_state.detected_domain = ""

if "skills" not in st.session_state:
    st.session_state.skills = []

if "score" not in st.session_state:
    st.session_state.score = 0

if "matched_skills" not in st.session_state:
    st.session_state.matched_skills = []

if "missing_skills" not in st.session_state:
    st.session_state.missing_skills = []

if "recommendation" not in st.session_state:
    st.session_state.recommendation = ""

if "candidate_name" not in st.session_state:
    st.session_state.candidate_name = ""

if "email" not in st.session_state:
    st.session_state.email = "Not detected"

if "phone" not in st.session_state:
    st.session_state.phone = "Not detected"

if "report_file" not in st.session_state:
    st.session_state.report_file = ""


# ---------------- CSS ----------------

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp{
    background: linear-gradient(to right,#eef2ff,#f8fafc);
}

.big-title{
    font-size:70px !important;
    font-weight:800;
    color:#2563EB;
    margin-bottom:0px;
    line-height:1.1;
}

.sub-title{
    color:#64748B;
    font-size:44px;
    font-weight:500;
    margin-top:-10px;
    margin-bottom:30px;
}

div[data-testid="metric-container"]{

    background:white;

    border-radius:20px;

    padding:25px;

    border:1px solid #E5E7EB;

    box-shadow:0px 8px 25px rgba(0,0,0,0.08);

    transition:0.3s;

}

div[data-testid="metric-container"]:hover{

    transform:translateY(-5px);

    box-shadow:0px 12px 30px rgba(0,0,0,0.15);

}

div.stButton > button{

    width:100%;

    height:55px;

    border-radius:12px;

    font-size:22px;

    font-weight:600;

    background:#2563EB;

    color:white;

    border:none;

}

div.stButton > button:hover{

    background:#1D4ED8;

}

textarea{

    font-size:18px !important;

}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<h1 class='big-title'>
🤖 AI Resume Screening System
</h1>
""", unsafe_allow_html=True)

st.markdown(
    "<p class='sub-title'>Smart AI Powered Hiring Platform</p>",
    unsafe_allow_html=True
)

st.markdown("---")

st.markdown("""
<div style="
background:white;
padding:25px;
border-radius:20px;
box-shadow:0px 5px 15px rgba(0,0,0,0.08);
margin-bottom:30px;
">
<h2 style="color:#2563EB;">👋 Welcome Recruiter</h2>

<p style="font-size:20px;color:#555;">
Find the best candidate faster using Artificial Intelligence.
Upload resumes, compare them with job descriptions, and shortlist candidates automatically.
</p>

</div>
""", unsafe_allow_html=True)

st.divider()


# ---------------- DASHBOARD ----------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.info("📄 Total Resumes\n\n### 0")

with c2:
    st.success("⭐ Shortlisted\n\n### 0")

with c3:
    st.error("❌ Rejected\n\n### 0")

with c4:
    st.warning("🎯 Average Score\n\n### 0%")

st.divider()


# ---------------- UPLOAD SECTION ----------------

left, right = st.columns([1, 1])

with left:

    st.markdown("## 📄 Upload Resume")

    resume = st.file_uploader(
        "Choose Resume",
        type=["pdf", "docx"]
    )


with right:

    st.subheader("📝 Job Description")

    job_description = st.text_area(
        "Paste Job Description",
        height=220
    )


# ---------------- ANALYZE BUTTON ----------------

if st.button("🔍 Analyze Resume", use_container_width=True):

    st.session_state.analysis_done = False

    if resume is None:

        st.error("Please upload a resume.")

    elif job_description.strip() == "":

        st.error("Please enter the Job Description.")

    else:

        with st.spinner("🤖 AI is analyzing the resume..."):

            resume_text = extract_text(resume)

            if not is_resume(resume_text):

                st.error("❌ This does not appear to be a resume.")

                st.warning(
                    "Please upload a valid Resume/CV. "
                    "Other documents such as assignments, reports, "
                    "question papers and certificates are not supported."
                )

                st.stop()

            detected_domain, skills = extract_skills(resume_text)

            ai_results = analyze_resume_with_ai(
            resume_text,
            skills,
            job_description
            )

            score = ai_results["final_score"]

            matched_skills = ai_results["matched_skills"]

            missing_skills = ai_results["missing_skills"]

            semantic_score = ai_results["semantic_score"]

            skill_score = ai_results["skill_score"]

            candidate_name = os.path.splitext(resume.name)[0]

            email = "Not detected"
            phone = "Not detected"

            if score >= 80:

                recommendation = "⭐ Highly Suitable"

            elif score >= 60:

                recommendation = "✅ Suitable"

            elif score >= 40:

                recommendation = "⚠️ Partially Suitable"

            else:

                recommendation = "❌ Needs Improvement"


            # ---------------- SAVE DATA ----------------
            try:
        

                save_candidate(
                    candidate_name,
                    email,
                    phone,
                    detected_domain,
                    score,
                    matched_skills,
                    missing_skills,
                    recommendation
                    )

                st.success("Candidate details saved successfully!")

            except Exception as e:

                st.error(f"Database saving failed: {e}")


            # ---------------- SAVE SESSION RESULTS ----------------

            st.session_state.resume_text = resume_text
            st.session_state.detected_domain = detected_domain
            st.session_state.skills = skills
            st.session_state.score = score
            st.session_state.semantic_score = semantic_score
            st.session_state.skill_score = skill_score
            st.session_state.matched_skills = matched_skills
            st.session_state.missing_skills = missing_skills
            st.session_state.recommendation = recommendation
            st.session_state.candidate_name = candidate_name
            st.session_state.email = email
            st.session_state.phone = phone


            # ---------------- GENERATE PDF REPORT ----------------

            report_file = "candidate_report.pdf"

            try:

                generate_report(
                    report_file,
                    candidate_name,
                    email,
                    phone,
                    detected_domain,
                    score,
                    matched_skills,
                    missing_skills,
                    recommendation
                )

                st.session_state.report_file = report_file

            except Exception:

                st.session_state.report_file = ""


            st.session_state.analysis_done = True


# ---------------- RESULTS ----------------

if st.session_state.analysis_done:

    st.success("Resume uploaded successfully!")

    st.subheader("📄 Resume Preview")

    st.text_area(
        "",
        st.session_state.resume_text,
        height=250
    )


    # ---------------- CANDIDATE INFORMATION ----------------

    st.subheader("👤 Candidate Information")

    candidate_col1, candidate_col2 = st.columns(2)

    with candidate_col1:

        st.info(
            f"**Candidate Name:** "
            f"{st.session_state.candidate_name}"
        )

        st.info(
            f"**Email:** "
            f"{st.session_state.email}"
        )

    with candidate_col2:

        st.info(
            f"**Phone:** "
            f"{st.session_state.phone}"
        )

        st.info(
            f"**Detected Domain:** "
            f"{st.session_state.detected_domain}"
        )


    # ---------------- DOMAIN ----------------

    st.subheader("🎯 Detected Domain")

    st.success(
        st.session_state.detected_domain
    )


    # ---------------- SKILLS ----------------

    st.subheader("💡 Skills Detected")

    if st.session_state.skills:

        st.success(
            ", ".join(st.session_state.skills)
        )

    else:

        st.warning("No skills detected.")


    # ---------------- MATCH SCORE ----------------

    st.subheader("🎯 Resume Match Score")

    st.subheader("🧠 AI Analysis Breakdown")

metric1, metric2 = st.columns(2)

with metric1:
    st.metric(
        "Semantic AI Similarity",
        f"{st.session_state.semantic_score}%"
    )

with metric2:
    if st.session_state.skill_score is not None:
        st.metric(
            "Skill Match Score",
            f"{st.session_state.skill_score}%"
        )
    else:
        st.info("No recognized job skills found.")

    score_value = max(
        0,
        min(
            100,
            st.session_state.score
        )
    )

    st.progress(score_value / 100)

    st.success(
        f"{st.session_state.score}% Match"
    )


    # ---------------- MATCHING SKILLS ----------------

    st.subheader("✅ Matching Skills")

    if st.session_state.matched_skills:

        st.success(
            ", ".join(
                st.session_state.matched_skills
            )
        )

    else:

        st.warning(
            "No matching skills found."
        )


    # ---------------- MISSING SKILLS ----------------

    st.subheader("❌ Missing Skills")

    if st.session_state.missing_skills:

        st.warning(
            ", ".join(
                st.session_state.missing_skills[:10]
            )
        )

    else:

        st.success(
            "No missing skills detected."
        )


    # ---------------- AI RECOMMENDATION ----------------

    st.subheader("🤖 AI Recommendation")

    st.info(
        st.session_state.recommendation
    )


    # ---------------- DOWNLOAD REPORT ----------------

    if st.session_state.report_file:

        try:

            with open(
                st.session_state.report_file,
                "rb"
            ) as file:

                st.download_button(
                    label="📥 Download Candidate Report",
                    data=file,
                    file_name=(
                        f"{st.session_state.candidate_name}"
                        "_Resume_Report.pdf"
                    ),
                    mime="application/pdf",
                    use_container_width=True
                )

        except Exception:

            st.warning(
                "Candidate report could not be generated."
            )


st.write("")

st.divider()

st.write("")

st.divider()


# ---------------- CANDIDATE ANALYSIS ----------------

st.markdown("## 📊 Candidate Analysis")

col1, col2 = st.columns(2)

with col1:

    if st.session_state.analysis_done:

        st.progress(
            max(
                0,
                min(
                    100,
                    st.session_state.score
                )
            ) / 100
        )

    else:

        st.progress(0)

    st.caption("Resume Match Score")


with col2:

    if st.session_state.analysis_done:

        skill_total = (
            len(st.session_state.matched_skills)
            + len(st.session_state.missing_skills)
        )

        if skill_total > 0:

            skill_score = (
                len(st.session_state.matched_skills)
                / skill_total
            )

        else:

            skill_score = 0

        st.progress(skill_score)

    else:

        st.progress(0)

    st.caption("Skill Match")


st.divider()


# ---------------- RECENT CANDIDATES ----------------


# ---------------- RECENT CANDIDATES ----------------

st.markdown("## 👥 Recent Candidates")

try:
    candidates = get_candidates()

    if candidates:

        st.caption(f"Total candidates analyzed: {len(candidates)}")

        candidate_data = []

        for candidate in candidates[:10]:
            candidate_data.append({
                "Candidate": candidate[0],
                "Role": candidate[1],
                "Match Score": f"{candidate[2]}%",
                "Recommendation": candidate[3],
                "Analysis Date": candidate[4]
            })

        st.dataframe(
            candidate_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No candidate records available yet. Analyze a resume to see candidate details here.")

except Exception as e:
    st.error(f"Could not load candidate records: {e}")


st.divider()

# ---------------- ANALYTICS ----------------

# ---------------- ANALYTICS ----------------

st.markdown("## 📈 Analytics")

try:
    candidates = get_candidates()

    if candidates:

        analytics_df = pd.DataFrame(
            candidates,
            columns=[
                "Candidate",
                "Domain",
                "Score",
                "Recommendation",
                "Created At"
            ]
        )

        analytics_df["Score"] = pd.to_numeric(
            analytics_df["Score"],
            errors="coerce"
        ).fillna(0)

        total_candidates = len(analytics_df)

        highly_suitable = analytics_df[
            analytics_df["Recommendation"].str.contains(
                "Highly Suitable",
                case=False,
                na=False
            )
        ].shape[0]

        partially_suitable = analytics_df[
            analytics_df["Recommendation"].str.contains(
                "Partially Suitable",
                case=False,
                na=False
            )
        ].shape[0]

        needs_improvement = analytics_df[
            analytics_df["Recommendation"].str.contains(
                "Needs Improvement",
                case=False,
                na=False
            )
        ].shape[0]

        average_score = round(analytics_df["Score"].mean(), 1)

        # SUMMARY METRICS

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Analyses", total_candidates)
        col2.metric("Highly Suitable", highly_suitable)
        col3.metric("Partially Suitable", partially_suitable)
        col4.metric("Needs Improvement", needs_improvement)

        st.metric("Average Match Score", f"{average_score}%")

        st.divider()

        # RECOMMENDATION DISTRIBUTION

        st.markdown("### Candidate Recommendation Distribution")

        recommendation_counts = (
            analytics_df["Recommendation"]
            .value_counts()
            .reset_index()
        )

        recommendation_counts.columns = [
            "Recommendation",
            "Count"
        ]

        fig = px.pie(
            recommendation_counts,
            names="Recommendation",
            values="Count",
            hole=0.6
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # SCORE OVERVIEW

        st.markdown("### Candidate Match Scores")

        st.bar_chart(
            analytics_df["Score"]
        )

    else:
        st.info(
            "No candidate records available for analytics. "
            "Analyze a resume to view statistics."
        )

except Exception as e:
    st.error(f"Could not load analytics: {e}")


st.divider()

# ---------------- FOOTER ----------------

st.markdown("""
<center>

Made with ❤️ by Gauri L Purohit

</center>
""", unsafe_allow_html=True)