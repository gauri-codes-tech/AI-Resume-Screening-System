import streamlit as st

st.set_page_config(layout="wide")

st.markdown("""
<style>

.main{
background:#f4f7fc;
}

.title{
font-size:42px;
font-weight:bold;
color:#1F3C88;
}

.subtitle{
font-size:20px;
color:gray;
}

.card{
background:white;
padding:25px;
border-radius:15px;
box-shadow:0px 5px 15px rgba(0,0,0,0.15);
text-align:center;
}

</style>
""",unsafe_allow_html=True)

left,right=st.columns([4,1])

with left:
    st.markdown("<div class='title'>🤖 AI Resume Screening System</div>",unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Smart Hiring Platform powered by AI</div>",unsafe_allow_html=True)

with right:
    st.write("")
    st.button("👤 Recruiter")

st.write("")

col1,col2,col3,col4=st.columns(4)

with col1:
    st.metric("📄 Total Resumes","0","+0")

with col2:
    st.metric("⭐ Shortlisted","0","+0")

with col3:
    st.metric("❌ Rejected","0","+0")

with col4:
    st.metric("🎯 Average Score","0%")

st.divider()

st.subheader("📤 Upload Resume")

resume=st.file_uploader(
"Upload Resume",
type=["pdf","docx"]
)

st.subheader("📝 Job Description")

jd=st.text_area(
"Paste Job Description",
height=220
)

st.write("")

st.button("🔍 Analyze Resume",use_container_width=True)

st.divider()

left,right=st.columns(2)

with left:

    st.subheader("✅ Skills Found")

    st.info("No analysis yet")

with right:

    st.subheader("❌ Missing Skills")

    st.info("No analysis yet")

st.divider()

st.subheader("⭐ Recommendation")

st.warning("Waiting for Resume Analysis")