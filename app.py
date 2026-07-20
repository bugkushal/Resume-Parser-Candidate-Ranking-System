import time
from pathlib import Path

from parser.job_parser import JobParser
from parser.resume_parser import ResumeParser
from parser.reader import read_resume
from scorer.scorer import ResumeScorer
from models.match_model import MatchResult


job_description = """
Role Overview:  
We are seeking professionals with expertise in data science, machine learning, and AI-driven solutions to design, develop, and deploy models that solve real-world problems. The role involves working with structured and unstructured data, building predictive models, and collaborating with cross-functional teams to deliver insights and intelligent systems.

Key Responsibilities:

Collect, clean, and preprocess large datasets for analysis and modeling.

Develop and optimize machine learning algorithms (classification, regression, clustering, recommendation systems).

Implement deep learning architectures (CNNs, RNNs, LSTMs, Transformers) for NLP, vision, or speech tasks.

Apply statistical analysis and hypothesis testing to validate models.

Build and maintain ETL pipelines and integrate models into production systems.

Create data visualizations and dashboards to communicate insights.

Collaborate with product, engineering, and business teams to align models with organizational goals.

Stay updated with emerging AI/ML frameworks, tools, and research.

Required Skills:

Strong programming skills in Python, R, or Julia.

Experience with ML libraries: scikit-learn, TensorFlow, PyTorch, Hugging Face.

Knowledge of SQL/MySQL and database management.

Familiarity with data engineering tools (Spark, Hadoop, Airflow).

Proficiency in NLP techniques (Bag of Words, Word2Vec, Transformers).

Understanding of cloud platforms (AWS, Azure, GCP) for ML deployment.

Strong problem-solving and analytical skills.

Preferred Qualifications:

Bachelor’s/Master’s in Computer Science, Data Science, Statistics, or related field.

Experience with MLOps (CI/CD for ML, Docker, Kubernetes).

Exposure to domain-specific applications (finance, healthcare, legal tech, etc.).

Participation in Kaggle competitions or open-source ML projects.
"""


job_parser = JobParser()

resume_parser = ResumeParser()

scorer = ResumeScorer()


job = job_parser.parse(job_description)

results = []


for file in Path("resumes").iterdir():

    if file.suffix.lower() not in [".pdf", ".docx"]:

        continue

    print(file.name)

    text = read_resume(file)

    resume = resume_parser.parse(text)

    time.sleep(5)

    result = scorer.score(job, resume)

    time.sleep(5)

    results.append({

        "name": resume.name,

        "score": result.score,

        "details": result.details,

        "summary": result.summary

        

    })


results.sort(

    key=lambda x: x["score"],

    reverse=True

)

for candidate in results:
    print("-" * 50)

    print(f"Name: {candidate['name']}")
    print(f"Score: {candidate['score']}")

    print("Details:")
    print(candidate["details"])

    print("Summary:")
    print(candidate["summary"])

print("-" * 50)