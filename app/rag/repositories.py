from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.rag.models import Chunk
from app.rag.types import VectorType


async def add_chunks(
    session: AsyncSession,
    texts: list[str],
    vectors: list[VectorType],
) -> None:
    chunks = [
        Chunk(
            content=text,
            embedding=vector,
        )
        for text, vector in zip(texts, vectors)
    ]
    session.add_all(chunks)
    await session.flush()


async def search_chunks(
    session: AsyncSession, vector: VectorType, top_k: int, max_distance: float
) -> Sequence[Chunk]:
    distance = Chunk.embedding.cosine_distance(vector)
    query = (
        select(Chunk.id, Chunk.content, distance)
        .where(distance <= max_distance)
        .order_by(distance)
        .limit(top_k)
    )
    result = await session.execute(query)
    return result.all()
