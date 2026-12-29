
# AI Recruitment Assistant

An intelligent Resume Screening and Job Matching System built using Python and Streamlit.

## Features

- Upload candidate resumes in PDF format.
- Extract text from PDF resumes.
- Enter job descriptions.
- Identify candidate skills.
- Calculate job match percentage.
- Display matched and missing skills.
- Anonymize email addresses and phone numbers.
- Generate candidate improvement suggestions.
- Download candidate analysis reports as PDF.

## Technologies Used

- Python
- Streamlit
- Pandas
- PyPDF
- ReportLab
- Regular Expressions

## Project Structure

AI-Recruitment-Assistant/
│
├── app.py
├── resume_parser.py
├── job_matcher.py
├── anonymizer.py
├── suggestions.py
├── report_generator.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Run the application:

   streamlit run app.py

## How It Works

Upload a PDF resume, enter a job description, and click Analyze Resume.

The application extracts resume text, identifies skills, calculates a keyword-based match score, and generates improvement suggestions and a downloadable PDF report.

## Future Improvements

- AI-powered semantic resume matching.
- Candidate comparison dashboard.
- Improved personal information detection.
- Cloud deployment.
