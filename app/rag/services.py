from sqlalchemy.ext.asyncio import AsyncSession

from app.core.ai import get_embedding_model
from app.core.settings import settings
from app.rag.repositories import search_chunks
from app.rag.types import VectorType


async def get_context(session: AsyncSession, text: str, top_k: int) -> list[dict]:
    vector = await get_embedding_model().aembed_query(text=text)
    result = await search_chunks(
        session=session,
        vector=vector,
        top_k=top_k,
        max_distance=settings.ai.AI_MAX_DISTANCE,
    )
    return [{"id": id, "content": content} for id, content, _ in result]
