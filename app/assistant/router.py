from fastapi import APIRouter

from app.assistant import services
from app.assistant.schemas import (
    AnswerAgentShema,
    AnswerShema,
    QuestionAgentShema,
    QuestionShema,
    UploadTextShema,
)
from app.core.depends import SessionDep

router = APIRouter()


@router.post("/ask")
async def ask(session: SessionDep, data: QuestionShema) -> AnswerShema:
    result = await services.answer(
        sessoin=session,
        question=data.question,
        top_k=3,
    )
    return AnswerShema(answer=result)


@router.post("/ask/agent")
async def ask_agent(session: SessionDep, data: QuestionAgentShema) -> AnswerAgentShema:
    result = await services.answer_agent(
        sessoin=session,
        question=data.question,
        thread_id=data.thread_id,
        top_k=3,
    )
    return AnswerAgentShema(answer=result)


@router.post("/upload/text")
async def upload_text(session: SessionDep, data: UploadTextShema) -> None:
    await services.upload_text(
        session=session,
        data=data.text,
    )
