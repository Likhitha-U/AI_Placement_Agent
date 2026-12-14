
import fitz

def extract_resume_text(pdf_file):

    pdf = fitz.open(
        stream=pdf_file.read(),
        filetype="pdf"
    )

    text = ""

    for page in pdf:
        text += page.get_text() + "\n"

    pdf.close()

    if not text.strip():
        raise ValueError("No readable text found in PDF")

    return text
