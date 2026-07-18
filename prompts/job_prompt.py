def build_job_system_prompt(schema):

    return f"""
    You are an expert HR assistant.

    Analyze the job description.

    Return ONLY JSON matching

    {schema}
    """


def build_job_user_prompt(job_description):

    return f"""
    Analyze this Job Description

    {job_description}
    """