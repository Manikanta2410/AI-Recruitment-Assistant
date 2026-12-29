
import streamlit as st
from resume_parser import extract_resume_text
from job_matcher import analyze_match
from anonymizer import anonymize_resume
from suggestions import generate_suggestions
from report_generator import generate_report

st.set_page_config(
    page_title="AI Recruitment Assistant",
    page_icon="🤖",
    layout="wide"
)

# Store analysis results between page changes
if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "anonymized_text" not in st.session_state:
    st.session_state.anonymized_text = ""

if "original_text" not in st.session_state:
    st.session_state.original_text = ""

# Styling
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fc;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
[data-testid="stSidebar"] {
    background-color: #111c35;
}
[data-testid="stSidebar"] * {
    color: white;
}
.hero {
    background: linear-gradient(120deg, #172554, #2563eb);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 34px;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    text-align: center;
}
.metric-number {
    font-size: 32px;
    font-weight: bold;
    color: #2563eb;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 🤖 AI Recruiter")
    st.markdown("---")
    st.markdown("### Navigation")

    page = st.radio(
        "Go to",
        [
            "🏠 Resume Screening",
            "📊 Candidate Analysis",
            "🔒 Resume Privacy",
            "📥 PDF Reports"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.caption("AI Recruitment Assistant")
    st.caption("Resume Screening System")

# Header
st.markdown("""
<div class="hero">
    <h1>AI Recruitment Assistant 🚀</h1>
    <p>Smart Resume Screening & Job Matching Platform</p>
    <p>Analyze candidate skills and identify job suitability.</p>
</div>
""", unsafe_allow_html=True)

# PAGE 1: RESUME SCREENING
if page == "🏠 Resume Screening":

    st.header("📄 Candidate Screening")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Upload Candidate Resume")
        resume = st.file_uploader(
            "Upload PDF Resume",
            type=["pdf"],
            key="resume_upload"
        )

    with col2:
        st.subheader("Job Requirements")
        job_description = st.text_area(
            "Paste Job Description",
            height=180,
            placeholder="Enter job requirements...",
            key="job_description"
        )

    if st.button("🚀 Analyze Candidate", use_container_width=True):

        if resume is None:
            st.warning("Please upload a PDF resume.")

        elif not job_description.strip():
            st.warning("Please enter a job description.")

        else:
            with st.spinner("Analyzing candidate..."):

                resume_text = extract_resume_text(resume)

                if resume_text.startswith("Error reading PDF:"):
                    st.error(resume_text)

                elif not resume_text:
                    st.warning("No readable text found in this PDF.")

                else:
                    results = analyze_match(
                        resume_text,
                        job_description
                    )

                    suggestions = generate_suggestions(
                        results["missing_skills"]
                    )

                    st.session_state.analysis = {
                        "results": results,
                        "suggestions": suggestions
                    }

                    st.session_state.original_text = resume_text

                    st.session_state.anonymized_text = (
                        anonymize_resume(resume_text)
                    )

                    st.success("Analysis completed successfully!")

                    st.info(
                        "Click Candidate Analysis in the sidebar "
                        "to view your results."
                    )

# PAGE 2: CANDIDATE ANALYSIS
elif page == "📊 Candidate Analysis":

    st.header("📊 Candidate Analysis")

    if st.session_state.analysis is None:
        st.warning("Please analyze a resume first.")
    else:
        results = st.session_state.analysis["results"]
        suggestions = st.session_state.analysis["suggestions"]

        score = results["match_score"]

        score_col, matched_col, missing_col = st.columns(3)

        with score_col:
            st.markdown(f"""
            <div class="metric-card">
                <div>🎯 Job Match Score</div>
                <div class="metric-number">{score}%</div>
            </div>
            """, unsafe_allow_html=True)

        with matched_col:
            st.markdown(f"""
            <div class="metric-card">
                <div>✅ Matched Skills</div>
                <div class="metric-number">
                    {len(results["matched_skills"])}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with missing_col:
            st.markdown(f"""
            <div class="metric-card">
                <div>❌ Missing Skills</div>
                <div class="metric-number">
                    {len(results["missing_skills"])}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.progress(score / 100)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Skills")
            for skill in results["matched_skills"]:
                st.success(skill.title())

        with col2:
            st.subheader("❌ Missing Skills")
            for skill in results["missing_skills"]:
                st.error(skill.title())

        st.subheader("📌 All Skills Found in Resume")
        st.write(", ".join(results["resume_skills"]))

        st.subheader("💡 Improvement Suggestions")
        for suggestion in suggestions:
            st.info(suggestion)

# PAGE 3: RESUME PRIVACY
elif page == "🔒 Resume Privacy":

    st.header("🔒 Candidate Privacy")

    if not st.session_state.original_text:
        st.warning("Please analyze a resume first.")
    else:
        st.success("Resume privacy section")

        st.subheader("Anonymized Resume")
        st.caption("Email addresses and phone numbers are masked where detected.")

        st.text_area(
            "Protected Resume",
            value=st.session_state.anonymized_text,
            height=350
        )

        with st.expander("View Original Resume"):
            st.text_area(
                "Original Resume",
                value=st.session_state.original_text,
                height=350
            )

# PAGE 4: PDF REPORTS
elif page == "📥 PDF Reports":

    st.header("📥 Candidate Reports")

    if st.session_state.analysis is None:
        st.warning("Please analyze a resume first.")
    else:
        results = st.session_state.analysis["results"]
        suggestions = st.session_state.analysis["suggestions"]

        st.success("Your candidate report is ready!")

        st.metric(
            "Candidate Match Score",
            f"{results['match_score']}%"
        )

        pdf_report = generate_report(
            results,
            suggestions
        )

        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_report,
            file_name="candidate_analysis_report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# Footer
st.markdown("---")
st.caption(
    "AI Recruitment Assistant | Resume Screening & Job Matching System"
)
