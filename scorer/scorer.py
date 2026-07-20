import json

from config import client, MODEL

from models.match_model import MatchResult

from prompts.score_prompt import build_score_prompt


class ResumeScorer:

    def __init__(self):

        self.client = client

        self.model = MODEL

    def score(self, job, resume):

        schema = MatchResult.model_json_schema()

        prompt = build_score_prompt(job, resume, schema)

        response = self.client.chat.completions.create(

            model=self.model,

            messages=[

                {

                    "role": "user",

                    "content": "Return JSON.\n" + prompt

                }

            ],

            response_format={"type": "json_object"}

        )

        data = json.loads(response.choices[0].message.content)

        return MatchResult(**data)