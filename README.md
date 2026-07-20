# Resume Parser & Candidate Ranking System

## Overview

The Resume Parser & Candidate Ranking System is an LLM-powered application that automates the initial stages of the recruitment process. The application extracts structured information from job descriptions and resumes, compares candidates against the job requirements, and ranks them based on their overall match score.

The project is built using Python, Pydantic, and the Groq API, with an object-oriented architecture that separates responsibilities into different modules for better readability and maintainability.

This project also serves as my first hands-on project using Large Language Models (LLMs), where the focus was on understanding prompt engineering, structured JSON extraction, and organizing a real-world application using OOP principles.

---

# Features

* Parse job descriptions into structured data.
* Parse resumes (PDF and DOCX).
* Extract candidate information using an LLM.
* Compare resumes with a job description.
* Generate a candidate matching score.
* Rank candidates based on their scores.
* Support multiple resumes in a single execution.
* Validate all extracted data using Pydantic models.
* Modular project structure following OOP principles.

---

# Tech Stack

* Python
* Groq API
* Pydantic
* python-dotenv
* PyPDF
* python-docx
* pathlib

---

# Project Structure

```text
resume_parser/
│
├── app.py
├── config.py
│
├── models/
│   ├── job_model.py
│   ├── resume_model.py
│   └── match_model.py
│
├── parser/
│   ├── job_parser.py
│   ├── resume_parser.py
│   └── reader.py
│
├── scorer/
│   └── scorer.py
│
├── prompts/
│   ├── job_prompt.py
│   ├── resume_prompt.py
│   └── score_prompt.py
│
├── resumes/
│
├── .env
└── requirements.txt
```

---

# Workflow

1. Read the job description.
2. Parse the job description into a structured `Job` object.
3. Iterate through all resumes inside the `resumes` folder.
4. Read each resume.
5. Parse the resume into a structured `Resume` object.
6. Compare the resume with the job description.
7. Generate a matching score and detailed evaluation.
8. Store all candidate results.
9. Sort candidates based on their scores.
10. Display the highest and lowest ranked candidates.

---

# Object-Oriented Design

The project follows the Single Responsibility Principle by assigning one responsibility to each module.

### Models

* Define structured schemas using Pydantic.
* Validate extracted information.

### Parser

* Parse job descriptions.
* Parse resumes.
* Read PDF and DOCX files.

### Scorer

* Compare structured job and resume data.
* Generate candidate scores.

### Prompts

* Store reusable system and user prompts.
* Keep prompting logic separate from application logic.

### Config

* Load environment variables.
* Initialize the Groq client.
* Store model configuration.

---

# Installation

Clone the repository.

```bash
git clone https://github.com/bugkushal/Resume-Parser-Candidate-Ranking-System/tree/main
cd resume_parser
```

Create and activate a virtual environment.

```bash
uv venv

# Windows
.venv\Scripts\activate
```

Install dependencies.

```bash
uv add groq python-dotenv pydantic pypdf python-docx
```

Create a `.env` file.

```text
GROQ_API_KEY=YOUR_API_KEY
```

---

# Usage

Place one or more resumes inside the `resumes` folder.

Place the job description inside the `jobs` folder (or configure the path in `app.py`).

Run the application.

```bash
python app.py
```

The application will:

* Parse the job description.
* Parse every resume.
* Compare each resume against the job.
* Rank candidates based on their matching score.

---

# Learning Outcomes

This project helped me understand:

* Building my first application using Large Language Models.
* Prompt engineering using System Prompts and User Prompts.
* Structured JSON extraction using Pydantic schemas.
* Using the Groq API for LLM-based applications.
* Designing a modular project using Object-Oriented Programming.
* Separating responsibilities across multiple modules instead of writing everything in a single file.
* Creating reusable prompt builders.
* Reading and processing multiple document formats.
* Validating LLM outputs before using them in the application.

---

# Challenges Faced

Some of the major challenges during the project included:

* Refactoring a large single-file implementation into a modular project structure.
* Understanding how to organize an application using Object-Oriented Programming instead of keeping all logic in one script.
* Separating parsing, scoring, models, prompts, and configuration into independent components.
* Learning how different modules interact while keeping responsibilities separate.
* Working with the Groq API for structured LLM responses.
* Understanding how to use quadrants (system prompts and user prompts) effectively for different stages of the workflow.
* Building my first complete project using Large Language Models.

---

# Future Improvements

Potential improvements for future versions include:

* Export candidate rankings to CSV or Excel.
* Web interface using Streamlit.
* REST API using FastAPI.
* Support for additional resume formats.
* Batch processing with asynchronous requests.
* Database integration for storing parsed resumes and candidate scores.
* Better error handling and logging.
* Configurable scoring criteria.

---

# Acknowledgements

This project was built as a practical learning exercise to gain hands-on experience with Large Language Models, prompt engineering, object-oriented project structuring, and automated resume screening.
