import streamlit as st
from extractor import extract_text_from_pdf
from llm import analyze_resume
st.set_page_config(page_title="AI Resume Coach", page_icon="📄", layout="wide")
st.title("📄 AI Resume & Interview Coach")
st.caption(
    "Upload your resume and a job description to get skill gap analysis, "
    "improved resume bullet points, and tailored interview questions."
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Your Resume")
    uploaded = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
    resume_text = ""
    if uploaded:
        resume_text = extract_text_from_pdf(uploaded)
        if resume_text:
            st.success(f"Resume loaded successfully ({len(resume_text.split())} words).")
            with st.expander("View extracted text"):
                st.text(resume_text)
        else:
            st.error(
                "No text could be extracted. If this is a scanned PDF, "
                "please upload a text-based version."
            )

with col2:
    st.subheader("2. Job Description")
    jd_text = st.text_area("Paste the job description here", height=300)

if st.button("Analyze", type="primary"):
    if not resume_text or not jd_text.strip():
        st.warning("Please upload a resume and provide a job description.")
    else:
        try:
            with st.spinner("Analyzing your resume..."):
                result = analyze_resume(resume_text, jd_text)
            st.session_state["result"] = result
        except Exception as error:
            st.error(f"Analysis failed: {error}")

result = st.session_state.get("result")

if result:
    st.divider()
    st.header("Analysis Results")

    score_col, summary_col = st.columns([1, 3])
    score_col.metric("Match Score", f"{result.match_score}%")
    summary_col.write(result.summary)

    tab_gaps, tab_bullets, tab_questions = st.tabs(
        ["Skill Gaps", "Improved Bullet Points", "Interview Questions"]
    )

    with tab_gaps:
        if result.matched_skills:
            st.markdown("**Matched skills:** " + ", ".join(result.matched_skills))
        for gap in result.skill_gaps:
            with st.expander(f"{gap.skill}  ({gap.importance} priority)"):
                st.write(gap.suggestion)

    with tab_bullets:
        for item in result.improved_bullets:
            st.markdown(f"**Original:** {item.original}")
            st.markdown(f"**Improved:** {item.improved}")
            st.caption(item.reason)
            st.divider()

    with tab_questions:
        for item in result.interview_questions:
            with st.expander(f"[{item.category.title()}] {item.question}"):
                st.write(item.tip)
