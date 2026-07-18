import time
from pathlib import Path

from parser.job_parser import JobParser
from parser.resume_parser import ResumeParser
from parser.reader import read_resume
from scorer.scorer import ResumeScorer


job_description = """...."""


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

        "details": result.details

    })


results.sort(

    key=lambda x: x["score"],

    reverse=True

)

print(results)