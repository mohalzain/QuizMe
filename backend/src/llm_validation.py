from pydantic import BaseModel


class Template(BaseModel):
    question: str
    answers: list[str]
    correct: str


class Questions(BaseModel):
    questions: list[Template]