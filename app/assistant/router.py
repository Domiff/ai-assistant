from fastapi import APIRouter

from app.assistant.schemas import AnswerShema, QuestionShema
from app.assistant.services import answer
from app.core.depends import SessionDep

router = APIRouter()


@router.post("/ask")
async def ask(session: SessionDep, data: QuestionShema) -> AnswerShema:
    result = await answer(sessoin=session, question=data.question, top_k=3)
    return AnswerShema(answer=result)
