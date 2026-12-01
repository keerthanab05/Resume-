import streamlit as st
import pdfplumber
import re

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

# Skill database
SKILLS = [
    "python", "java", "sql", "html", "css", "javascript",
    "fastapi", "flask", "django", "machine learning",
    "deep learning", "pandas", "numpy", "matplotlib",
    "power bi", "tableau", "excel", "git", "github",
    "docker", "aws", "azure", "mysql", "postgresql",
    "mongodb", "scikit-learn", "tensorflow", "pytorch",
    "data analysis", "data visualization", "rest api",
    "communication", "problem solving", "statistics"
]

# Skill learning suggestions
SUGGESTIONS = {
    "python": "Practice Python basics, functions and projects.",
    "java": "Practice Java OOP and coding problems.",
    "sql": "Practice joins, subqueries and window functions.",
    "power bi": "Learn Power Query, DAX and dashboard creation.",
    "excel": "Learn pivot tables, lookup functions and charts.",
    "tableau": "Practice data visualization using Tableau.",
    "machine learning": "Learn regression, classification and model evaluation.",
    "deep learning": "Learn neural networks, CNNs and model training.",
    "git": "Learn Git commands and version control.",
    "github": "Create repositories and document your projects.",
    "docker": "Learn containers and Dockerfile basics.",
    "aws": "Learn AWS cloud services and deployment basics.",
    "pandas": "Practice data cleaning and data manipulation.",
    "numpy": "Learn arrays and numerical operations.",
    "matplotlib": "Practice creating data visualizations.",
    "rest api": "Learn API endpoints and HTTP methods.",
    "fastapi": "Build and test APIs using FastAPI.",
    "flask": "Build web applications using Flask.",
    "statistics": "Learn probability, descriptive statistics and hypothesis testing.",
    "data analysis": "Practice exploratory data analysis.",
    "data visualization": "Learn to communicate insights using charts.",
    "communication": "Practice presenting technical ideas clearly.",
    "problem solving": "Practice coding challenges and logical problems."
}

def extract_pdf_text(uploaded_file):
    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        # Match whole words or phrases
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def calculate_match(resume_skills, job_skills):
    if not job_skills:
        return 0

    matched = set(resume_skills) & set(job_skills)

    score = (len(matched) / len(set(job_skills))) * 100

    return round(score)


st.title("📄 Intelligent Job Matching & Resume Analyzer")

st.write(
    "Upload your resume and paste a job description "
    "to analyze your skills and job compatibility."
)

# Upload resume
uploaded_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)

# Enter job description
job_description = st.text_area(
    "Paste the job description here",
    height=250
)

# Analyze button
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please paste a job description.")

    else:
        resume_text = extract_pdf_text(uploaded_file)

        if not resume_text.strip():
            st.error(
                "No readable text found. "
                "This PDF may be scanned."
            )

        else:
            resume_skills = extract_skills(resume_text)
            job_skills = extract_skills(job_description)

            matched_skills = sorted(
                set(resume_skills) & set(job_skills)
            )

            missing_skills = sorted(
                set(job_skills) - set(resume_skills)
            )

            match_score = calculate_match(
                resume_skills,
                job_skills
            )

            st.divider()

            st.subheader("Analysis Results")

            st.metric(
                "Job Match Score",
                f"{match_score}%"
            )

            st.progress(match_score / 100)

            # Matched skills
            st.subheader("✅ Matched Skills")

            if matched_skills:
                st.write(", ".join(matched_skills))
            else:
                st.write("No matched skills found.")

            # Missing skills
            st.subheader("⚠️ Missing Skills")

            if missing_skills:
                st.write(", ".join(missing_skills))
            else:
                st.write("No missing skills found.")

            # Suggestions
            st.subheader("📚 Skill Improvement Suggestions")

            for skill in missing_skills:
                suggestion = SUGGESTIONS.get(
                    skill,
                    f"Explore learning resources for {skill}."
                )

                st.write(f"**{skill.title()}**: {suggestion}")

            # Resume skills
            st.subheader("📋 Skills Found in Your Resume")

            st.write(", ".join(resume_skills))

            # Download report
            report = f"""
RESUME ANALYSIS REPORT

Match Score: {match_score}%

Matched Skills:
{', '.join(matched_skills)}

Missing Skills:
{', '.join(missing_skills)}

Resume Skills:
{', '.join(resume_skills)}
"""

            st.download_button(
                label="Download Analysis Report",
                data=report,
                file_name="resume_analysis.txt",
                mime="text/plain"
            )