from langchain_core.language_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from sqlalchemy.ext.asyncio import AsyncSession

from app.assistant.schemas import AnswerShema
from app.core.ai.agent import agent
from app.core.ai.chat import chat_model
from app.core.ai.embedding import embeddings, splitter
from app.core.ai.prompts import SYSTEM_PROMPT
from app.rag.repositories import add_chunks
from app.rag.services import get_context


async def answer(session: AsyncSession, question: str, top_k: int) -> AnswerShema:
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
    llm = chat_model.with_structured_output(AnswerShema)
    chain = prompt | llm

    return await chain.ainvoke(
        {
            "context": context,
            "question": question,
        }
    )


async def answer_agent(question: str, thread_id: int, top_k: int) -> str:
    result = await agent.ainvoke(
        {
            "messages": [("human", question)],
        },
        config={"configurable": {"thread_id": thread_id}},
    )
    return result["messages"][-1].text


async def upload_text(session: AsyncSession, data: str) -> None:
    texts = splitter.split_text(text=data)
    vectors = [await embeddings.aembed_query(text) for text in texts]
    await add_chunks(session=session, texts=texts, vectors=vectors)
