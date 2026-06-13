# 🚀 JobPilot AI — Autonomous Job Application Tracker

## Overview

JobPilot AI is an AI-powered job application management system that helps job seekers optimize their resumes, analyze job descriptions, identify skill gaps, and track applications through an interactive dashboard.

The project combines Generative AI, resume analysis, and application tracking into a single platform.

---

## Features

### 📄 Resume Upload

* Upload resumes in PDF format
* Automatic text extraction

### 📊 ATS Score Analysis

* Calculates resume-job description match score
* Identifies matching skills
* Highlights missing skills
* Provides improvement suggestions

### 🎯 Skill Gap Analysis

* Compares resume against job requirements
* Identifies missing competencies
* Generates personalized learning roadmap

### 📂 Application Tracker

* Track companies and roles applied to
* Monitor application status
* Store data using SQLite

### 📈 Analytics Dashboard

* Total application metrics
* Status-wise application tracking
* Visual analytics using Plotly

---

## Tech Stack

* Python
* Streamlit
* Google Gemini API
* SQLite
* Pandas
* Plotly
* PyPDF
* Python Dotenv

---

## Project Structure

jobpilot-ai/

├── app.py

├── modules/

│   ├── resume_parser.py

│   ├── ats_score.py

│   ├── skill_gap.py

│   └── resume_rewriter.py

├── database/

│   └── database.py

├── jobpilot.db

├── requirements.txt

└── README.md

---

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Future Enhancements

* AI Resume Rewriter
* Interview Preparation Assistant
* Job Recommendation Engine
* Automated Application Tracking
* Email Notifications

---

## Author

Pallavi Gupta
