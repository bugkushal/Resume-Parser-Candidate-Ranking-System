from pydantic import BaseModel
from typing import List


class Project(BaseModel):
    name: str
    description: str
    tools: List[str]


class Resume(BaseModel):
    name: str
    email: str
    phone: str
    skills: List[str]
    education: List[str]
    experience: List[str]
    projects: List[Project]