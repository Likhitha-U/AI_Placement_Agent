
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
