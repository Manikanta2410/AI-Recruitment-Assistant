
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

st.title("🤖 AI Recruitment Assistant")
st.subheader("Resume Screening & Job Matching System")

st.write(
    "Upload a candidate's resume and enter a job description "
    "to analyze the candidate's suitability."
)

st.divider()

st.header("📄 Upload Resume")

resume = st.file_uploader(
    "Choose a resume (PDF)",
    type=["pdf"]
)

st.header("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Enter the job requirements..."
)

if st.button("Analyze Resume"):

    if resume is None:
        st.warning("Please upload a resume first.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        with st.spinner("Analyzing resume..."):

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

                anonymized_text = anonymize_resume(resume_text)

                suggestions = generate_suggestions(
                    results["missing_skills"]
                )

                st.success("Resume analysis completed!")

                st.divider()
                st.header("📊 Candidate Match Results")

                st.metric(
                    "Job Match Score",
                    f"{results['match_score']}%"
                )

                st.progress(results["match_score"] / 100)

                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("✅ Matched Skills")

                    if results["matched_skills"]:
                        for skill in results["matched_skills"]:
                            st.write(f"✓ {skill}")
                    else:
                        st.write("No matched skills found.")

                with col2:
                    st.subheader("❌ Missing Skills")

                    if results["missing_skills"]:
                        for skill in results["missing_skills"]:
                            st.write(f"• {skill}")
                    else:
                        st.write("No missing skills found.")

                st.divider()

                st.subheader("🧠 All Skills Found in Resume")

                st.write(
                    ", ".join(results["resume_skills"])
                    if results["resume_skills"]
                    else "No listed skills found."
                )

                st.divider()

                st.header("🔒 Candidate Anonymization")

                st.info(
                    "Personal email addresses and phone numbers "
                    "are hidden in this view."
                )

                with st.expander("View Anonymized Resume"):
                    st.text_area(
                        "Anonymized Resume Content",
                        value=anonymized_text,
                        height=300
                    )

                with st.expander("View Original Resume"):
                    st.text_area(
                        "Original Resume Content",
                        value=resume_text,
                        height=300
                    )

                st.divider()

                st.header("💡 Candidate Improvement Suggestions")

                for suggestion in suggestions:
                    st.write(f"• {suggestion}")

                st.divider()

                st.header("📥 Download Candidate Report")

                pdf_report = generate_report(
                    results,
                    suggestions
                )

                st.download_button(
                    label="Download PDF Report",
                    data=pdf_report,
                    file_name="candidate_analysis_report.pdf",
                    mime="application/pdf"
                )
