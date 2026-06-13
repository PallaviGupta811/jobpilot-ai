import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_gap(resume, jd):

    prompt = f"""
    Compare the resume and job description.

    Return:
    - Existing Skills
    - Missing Skills
    - Learning Roadmap

    Resume:
    {resume}

    Job Description:
    {jd}
    """

    response = model.generate_content(prompt)

    return response.text