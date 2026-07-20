from pydantic import BaseModel
from typing import List


class MatchDetails(BaseModel):
    matched_skills: List[str]
    missing_skills: List[str]
    matched_education: List[str]
    matched_projects: List[str]


class MatchResult(BaseModel):
    name: str
    score: float
    details: MatchDetails
    summary: str