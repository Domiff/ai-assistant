from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sqlalchemy.ext.asyncio import AsyncSession

from app.assistant.prompts import SYSTEM_PROMPT
from app.core.ai import get_chat_model, get_embedding_model
from app.core.settings import settings
from app.rag.repositories import add_chunks
from app.rag.services import get_context

splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.ai.AI_CHUNK_SIZE,
    chunk_overlap=settings.ai.AI_CHUNK_OVERLAP,
)


async def answer(sessoin: AsyncSession, question: str, top_k: int) -> str:
    context = await get_context(session=sessoin, text=question, top_k=top_k)

    if not context:
        return "В базе знаний нет информации для ответа на ваш вопрос"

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


async def upload_text(session: AsyncSession, data: str) -> None:
    embedding_model = get_embedding_model()
    texts = splitter.split_text(text=data)
    vectors = [await embedding_model.aembed_query(text) for text in texts]
    await add_chunks(session=session, texts=texts, vectors=vectors)
