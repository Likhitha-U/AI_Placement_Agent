# AI Placement Preparation Agent

An AI-powered application that analyzes resumes and provides personalized feedback based on the user's target job role.

## Features

- **PDF Resume Upload:** Upload resumes in PDF format.
- **Text Extraction:** Extract resume content using PyMuPDF.
- **AI Resume Analysis:** Uses Google Gemini API to analyze resume content.
- **Skill Identification:** Identifies technical skills and strengths.
- **Skill Gap Analysis:** Highlights missing skills for the selected job role.
- **Improvement Suggestions:** Provides recommendations to improve the resume.

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- Python-dotenv

## Project Structure

AI_Placement_Agent/
├── app.py
├── pdf_reader.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

## Installation and Setup

1. Clone the repository:

git clone AI_Placement_Agent
cd AI_Placement_Agent

2. Create a virtual environment:

python -m venv venv

3. Activate it on Windows:

venv\Scripts\activate

4. Install dependencies:

pip install -r requirements.txt

5. Create a `.env` file in the project directory:

GOOGLE_API_KEY=your_gemini_api_key

6. Run the application:

streamlit run app.py

## Current Status

The initial version supports PDF resume uploading, text extraction and Gemini-powered resume analysis.

## Future Enhancements

- Job description matching
- Multi-agent workflow using LangGraph
- RAG implementation with ChromaDB
- Personalized interview preparation
- Automated interview answer evaluation