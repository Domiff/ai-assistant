from langchain_core.language_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sqlalchemy.ext.asyncio import AsyncSession

from app.assistant.schemas import AnswerShema
from app.core.ai import SYSTEM_PROMPT, get_agent, get_embedding_model
from app.core.settings import settings
from app.rag.repositories import add_chunks
from app.rag.services import get_context

splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.ai.AI_CHUNK_SIZE,
    chunk_overlap=settings.ai.AI_CHUNK_OVERLAP,
)


async def answer(
    session: AsyncSession, question: str, top_k: int, chat_model: BaseChatModel
) -> AnswerShema:
    context = await get_context(session=session, text=question, top_k=top_k)

    if not context:
        return AnswerShema(
            answer="В базе знаний нет информации для ответа на ваш вопрос"
        )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("human", "Контекст: {context}. Вопрос: {question}"),
            ("system", SYSTEM_PROMPT),
        ]
    )
    chat_model = chat_model.with_structured_output(
        schema=AnswerShema,
    )
    chain = prompt | chat_model
    return await chain.ainvoke(
        {
            "context": context,
            "question": question,
        }
    )


async def answer_agent(question: str, thread_id: int, top_k: int) -> str:
    agent = get_agent()
    result = await agent.ainvoke(
        {
            "messages": [("human", question)],
        },
        config={"configurable": {"thread_id": thread_id}},
    )
    return result["messages"][-1].text


async def upload_text(session: AsyncSession, data: str) -> None:
    embedding_model = get_embedding_model()
    texts = splitter.split_text(text=data)
    vectors = [await embedding_model.aembed_query(text) for text in texts]
    await add_chunks(session=session, texts=texts, vectors=vectors)
