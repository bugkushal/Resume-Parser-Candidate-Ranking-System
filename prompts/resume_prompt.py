def build_resume_system_prompt(schema):

    return f"""
    You are an expert Resume Parser.

    Return JSON matching

    {schema}
    """


def build_resume_user_prompt(resume_text):

    return f"""
    Parse this Resume

    {resume_text}
    """