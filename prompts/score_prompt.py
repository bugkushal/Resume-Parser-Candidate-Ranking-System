def build_score_prompt(job, resume, schema):

    return f"""
You are a resume ranking assistant.

Compare the resume with the job description.

Return ONLY valid JSON.

Your response must follow this schema:

{schema}

Requirements:
- Calculate a match score between 0 and 1.
- Identify matched skills.
- Identify missing skills.
- Identify relevant education.
- Identify relevant projects.
- Provide a brief hiring summary in 1-2 sentences.
Generate a brief recruiter summary.

The summary should:
- Mention strongest candidate qualities
- Mention important missing skills
- Be 1-2 sentences only"

Job Description:
{job}

Resume:
{resume}
"""