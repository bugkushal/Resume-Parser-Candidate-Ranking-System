import json

from config import client, MODEL

from models.job_model import JobD

from prompts.job_prompt import (
    build_job_system_prompt,
    build_job_user_prompt
)


class JobParser:

    def __init__(self):

        self.client = client

        self.model = MODEL

    def parse(self, job_description):

        schema = JobD.model_json_schema()

        messages = [

            {

                "role": "system",

                "content": build_job_system_prompt(schema)

            },

            {

                "role": "user",

                "content": build_job_user_prompt(job_description)

            }

        ]

        response = self.client.chat.completions.create(

            model=self.model,

            messages=messages,

            response_format={"type": "json_object"}

        )

        data = json.loads(response.choices[0].message.content)

        return JobD(**data)