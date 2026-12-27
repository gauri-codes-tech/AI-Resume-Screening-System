
# AI-Powered Resume Screening and Job Matching System

An AI-powered application that analyzes resumes and evaluates their relevance to a given job description using semantic similarity and skill-based matching.

## Project Overview

The AI Resume Screening System helps simplify the initial resume evaluation process. Users can upload a resume, provide a job description, and receive an automated analysis with matching scores, relevant skills, missing skills, and a screening recommendation.

## Features

- Upload resumes in PDF and DOCX formats.
- Extract text from uploaded resumes.
- Identify technical skills and candidate domains.
- Compare resumes with job descriptions.
- AI-based semantic similarity using Sentence Transformers.
- Skill-based matching analysis.
- Combined resume matching score.
- Identify matched and missing skills.
- Generate downloadable PDF assessment reports.
- Store candidate analysis records using SQLite.
- Display candidate information and analytics through a Streamlit dashboard.

## Technologies Used

- Python
- Streamlit
- Sentence Transformers
- Scikit-learn
- Pandas
- Plotly
- SQLite
- PDFPlumber
- Python-docx
- ReportLab

## AI Model

The application uses the pretrained `sentence-transformers/all-MiniLM-L6-v2` model to calculate semantic similarity between resume content and job descriptions.

The final matching score combines:
- Semantic similarity: 70%
- Skill matching: 30%

The score is an automated matching estimate, not a hiring probability.

## Project Structure

```text
AI_Resume_Screening_System/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── database.py
│
├── resume_parser/
│   └── parser.py
│
├── reports/
│   └── report_generator.py
│
├── utils/
│   ├── ai_matcher.py
│   ├── matcher.py
│   ├── resume_validator.py
│   ├── skill_database.py
│   └── skill_extractor.py
│
└── pages/
    ├── About.py
    ├── Dashboard.py
    ├── Home.py
    └── Resume_analyzer.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Resume_Screening_System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

Note: The pretrained Sentence Transformer model may download automatically the first time it is used.

## Database

Candidate analysis records are stored locally using SQLite.

The database file is excluded from the Git repository to avoid publishing candidate information.

## Disclaimer

This application provides automated resume matching estimates for assistance in the initial screening process. Final recruitment decisions should always involve human evaluation.
