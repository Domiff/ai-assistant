from enum import StrEnum
from pydantic import BaseModel


class QuestionShema(BaseModel):
    question: str


class AnswerShema(BaseModel):
    answer: str


class QuestionAgentShema(BaseModel):
    question: str


class AnswerAgentShema(BaseModel):
    answer: str


class UploadTextShema(BaseModel):
    text: str
