
import streamlit as st
import os

from dotenv import load_dotenv
from google import genai

from pdf_reader import extract_resume_text


# Load API key
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)


# Application title
st.title("AI Placement Preparation Agent")

st.write(
    "Upload your resume and get AI-powered resume analysis."
)


# PDF upload
uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf"]
)


# Target job role
role = st.text_input(
    "Enter your target job role"
)


# Analyze button
if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.error("Please upload your resume.")

    elif not role.strip():
        st.error("Please enter your target job role.")

    else:
        try:

            # Extract resume text
            resume_text = extract_resume_text(uploaded_file)

            st.subheader("Extracted Resume Text")

            st.text_area(
                "Resume Content",
                resume_text,
                height=200
            )

            # Prepare Gemini prompt
            prompt = f"""
            You are a professional resume analyzer.

            Analyze the following resume for the job role:
            {role}

            Resume:
            {resume_text}

            Provide:

            1. Technical Skills
            2. Strengths
            3. Missing Skills
            4. Improvement Suggestions
            5. Overall Resume Feedback

            Give practical and honest suggestions.
            Do not invent skills or experience.
            """

            # Generate AI response
            with st.spinner("Analyzing your resume..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            # Display analysis
            st.subheader("Resume Analysis")

            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")
st.title("Job Description")
jd = st.text_input(
    "Paste the job description here..."
)

if st.button("Match Job Description"):

    if jd.strip() is None:
        st.error("Please upload the Job Description")


    else:
        try:

            # Extract resume text
            resume_text = extract_resume_text(uploaded_file)

            st.subheader("Extracted Resume Text")

            st.text_area(
                "Resume Content",
                resume_text,
                height=200
            )

            # Prepare Gemini prompt
            prompt = f"""
                    You are an expert technical recruiter and career advisor.

                    Analyze the candidate's resume against the provided job description.
                    RESUME:{resume_text}
                    JOB DESCRIPTION:{jd}
                    Provide a detailed and honest job matching report with the following sections:
                    1. **Job Match Score:** Give an estimated match percentage based on the candidate's skills, qualifications, and experience relevant to the job requirements. Explain the score briefly.

                    2. **Matching Skills:** Identify skills and technologies present in both the resume and job description.
                    3. **Missing Skills:** Identify important skills mentioned in the job description but not found in the resume.

                    4. **Partially Matching Skills:** Identify related skills or knowledge that may partially satisfy the job requirements.

                    5. **Candidate Strengths:** Highlight the candidate's relevant projects, technical skills, certifications, and experience.

                    6. **Skill Gap Analysis:** Explain which missing skills the candidate should prioritize learning.

                    7. **Personalized Recommendations:** Suggest practical improvements to increase the candidate's suitability for the role.

                    Important instructions:
                    - Base your analysis strictly on the provided resume and job description.
                    - Do not invent skills, qualifications, certifications, or work experience.
                    - Do not assume that a missing skill is known by the candidate.
                    - Consider project experience and academic experience where relevant.
                    - Be specific, objective, and beginner-friendly.
                    - Distinguish between mandatory and preferred job requirements whenever possible.
                    - Do not guarantee interview selection or job placement."""

            # Generate AI response
            with st.spinner("Analyzing your resume..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            # Display analysis
            st.subheader("Resume Analysis")

            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")
