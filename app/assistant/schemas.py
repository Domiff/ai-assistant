from pydantic import BaseModel


class QuestionShema(BaseModel):
    question: str


class AnswerShema(BaseModel):
    answer: str


class QuestionAgentShema(BaseModel):
    question: str
    thread_id: int


class AnswerAgentShema(BaseModel):
    answer: str


class UploadTextShema(BaseModel):
    text: str
