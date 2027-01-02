from app.core.ai.chat import chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.language_models import BaseChatModel
from langchain_core.runnables import Runnable
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.state import CompiledStateGraph

from app.core.ai.prompts import SYSTEM_PROMPT
from app.core.db import session_maker
from app.core.settings import settings
from app.rag.services import get_context

memory_saver = InMemorySaver()


@tool
async def search(text: str):
    """Get context from database. Use this tool before to answer"""

    async with session_maker() as session:
        return await get_context(session=session, text=text, top_k=3)


agent = create_agent(
        model=chat_model,
        checkpointer=memory_saver,
        system_prompt=SYSTEM_PROMPT,
        tools=[search],
    )
