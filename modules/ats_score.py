import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Create model
model = genai.GenerativeModel("gemini-2.5-flash")


def get_ats_score(resume, jd):

    prompt = f"""
You are an Applicant Tracking System (ATS).

Analyze how well the resume matches the job description.

Your response MUST follow this exact structure:

ATS Score: <number>/100

Matching Skills:
- skill1
- skill2
- skill3

Missing Skills:
- skill1
- skill2
- skill3

Suggestions:
- suggestion1
- suggestion2
- suggestion3

Resume:
{resume}

Job Description:
{jd}
"""

    response = model.generate_content(prompt)

    print("===== ATS RESPONSE =====")
    print(response.text)

    return response.text