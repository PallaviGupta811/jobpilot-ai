import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def rewrite_resume(resume, jd):

    prompt = f"""
You are an expert resume writer.

Rewrite and optimize the following resume
for the given job description.

Instructions:

- Improve ATS compatibility
- Include relevant keywords naturally
- Strengthen bullet points
- Quantify achievements where possible
- Keep the content professional
- Do not invent fake experience

Resume:
{resume}

Job Description:
{jd}
"""

    response = model.generate_content(prompt)

    return response.text