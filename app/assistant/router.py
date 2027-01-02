from fastapi import APIRouter

from app.assistant import services
from app.assistant.depends import ChatModel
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
async def ask(
    session: SessionDep, data: QuestionShema, chat_model: ChatModel
) -> AnswerShema:
    return await services.answer(
        session=session, question=data.question, top_k=3, chat_model=chat_model
    )


@router.post("/ask/agent")
async def ask_agent(session: SessionDep, data: QuestionAgentShema) -> AnswerAgentShema:
    result = await services.answer_agent(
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
