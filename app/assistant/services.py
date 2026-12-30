from langchain_core.prompts import ChatPromptTemplate
from sqlalchemy.ext.asyncio import AsyncSession

from app.assistant.prompts import SYSTEM_PROMPT
from app.core.ai import get_chat_model
from app.rag.services import get_context


async def answer(sessoin: AsyncSession, question: str, top_k: int) -> str:
    context = await get_context(session=sessoin, text=question, top_k=top_k)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("human", "Контекст: {context}. Вопрос: {question}"),
            ("system", SYSTEM_PROMPT),
        ]
    )
    chain = prompt | get_chat_model()
    return (
        await chain.ainvoke(
            {
                "context": context,
                "question": question,
            }
        )
    ).text
