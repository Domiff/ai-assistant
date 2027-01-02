from pydantic import BaseModel, Field


class QuestionShema(BaseModel):
    question: str


class AnswerShema(BaseModel):
    answer: str
    source_ids: list[int] = Field(
        description="ID использованных документов", default_factory=list
    )


class QuestionAgentShema(BaseModel):
    question: str
    thread_id: int


class AnswerAgentShema(BaseModel):
    answer: str


class UploadTextShema(BaseModel):
    text: str
