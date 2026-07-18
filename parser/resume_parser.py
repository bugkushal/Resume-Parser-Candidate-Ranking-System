import json

from config import client, MODEL

from models.resume_model import Resume

from prompts.resume_prompt import (
    build_resume_system_prompt,
    build_resume_user_prompt
)


class ResumeParser:

    def __init__(self):

        self.client = client

        self.model = MODEL

    def parse(self, resume_text):

        schema = Resume.model_json_schema()

        messages = [

            {

                "role": "system",

                "content": build_resume_system_prompt(schema)

            },

            {

                "role": "user",

                "content": build_resume_user_prompt(resume_text)

            }

        ]

        response = self.client.chat.completions.create(

            model=self.model,

            messages=messages,

            response_format={"type": "json_object"}

        )

        data = json.loads(response.choices[0].message.content)

        return Resume(**data)