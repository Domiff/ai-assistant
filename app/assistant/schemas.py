from pydantic import BaseModel


class QuestionShema(BaseModel):
    question: str


class AnswerShema(BaseModel):
    answer: str
