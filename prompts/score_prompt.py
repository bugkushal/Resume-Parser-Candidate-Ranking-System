def build_score_prompt(job, resume, schema):

    return f"""
    Compare

    JOB

    {job.model_dump_json(indent=2)}

    RESUME

    {resume.model_dump_json(indent=2)}

    Return

    {schema}
    """