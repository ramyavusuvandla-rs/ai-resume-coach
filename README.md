# AI Resume & Interview Coach

An AI-powered web application that helps job seekers evaluate their resumes against target job descriptions, identify skill gaps, strengthen resume content, and prepare for interviews.

[**Live Demo**](#) · [Report an Issue](https://github.com/ramyavusuvandla-rs/ai-resume-coach/issues)

> Replace the `#` above with your deployed Streamlit app URL.

---

## Overview

Tailoring a resume and preparing for interviews for every application is time-consuming. This project uses Generative AI to deliver personalized, job-specific feedback in seconds, covering resume analysis, skill gap identification, content improvement, and interview preparation, all in a single workflow.

## Key Features

| Feature | Description |
|---|---|
| **Resume Upload** | Upload a resume in PDF format for automatic text extraction. |
| **Job Description Analysis** | Compare the resume against a target job description. |
| **Match Score** | Receive an estimated resume-to-job match score. |
| **Skill Gap Analysis** | See which required skills are present and which need improvement. |
| **Resume Improvement** | Generate job-specific, impact-focused resume bullet points. |
| **Interview Preparation** | Get tailored interview questions based on your resume and the role. |
| **Structured Output** | Results are validated against defined schemas for consistent, readable reports. |

## Tech Stack

| Category | Technology |
|---|---|
| Language | Python |
| Web Framework | Streamlit |
| LLM | Google Gemini API |
| Data Validation | Pydantic |
| PDF Parsing | PyPDF |
| Configuration | python-dotenv |

## Project Structure

```
ai-resume-coach/
├── app.py             # Streamlit user interface and application flow
├── extractor.py       # PDF text extraction
├── llm.py             # Gemini API integration
├── prompts.py         # Prompt templates
├── schemas.py         # Pydantic models for structured output
├── requirements.txt   # Project dependencies
├── .env.example       # Sample environment configuration
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.9 or higher
- A Google Gemini API key ([get one here](https://aistudio.google.com/app/apikey))

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/ramyavusuvandla-rs/ai-resume-coach.git
   cd ai-resume-coach
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   ```

   - Windows: `venv\Scripts\activate`
   - macOS / Linux: `source venv/bin/activate`

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Copy `.env.example` to `.env` in the project root and add your API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

5. **Run the application**

   ```bash
   streamlit run app.py
   ```

   The app will open at `http://localhost:8501`.

## Usage

1. Upload your resume as a PDF.
2. Paste the target job description.
3. Run the analysis.
4. Review your match score, skill gaps, improved bullet points, and interview questions.

## Security

- API credentials are loaded from environment variables.
- The `.env` file is excluded from version control via `.gitignore`.
- Never commit or publicly share your API key.

## Roadmap

- Support for DOCX resumes
- Downloadable analysis report
- Mock interview mode with answer feedback

## Author

**Ramya Sree Vusuvandla**
GitHub: [@ramyavusuvandla-rs](https://github.com/ramyavusuvandla-rs) · LinkedIn: [vusuvandlaramyasree](https://linkedin.com/in/vusuvandlaramyasree)
