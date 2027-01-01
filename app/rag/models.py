from pgvector.sqlalchemy import Vector
from sqlalchemy import Index, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base
from app.core.settings import settings
from app.rag.types import VectorType


class Chunk(Base):
    __tablename__ = "chunks"
    __table_args__ = (
        Index(
            "ix_chunks_embedding",
            "embedding",
            postgresql_using="hnsw",
            postgresql_ops={"embedding": "vector_cosine_ops"},
        ),
    )

    content: Mapped[str] = mapped_column(Text)
    embedding: Mapped[VectorType] = mapped_column(Vector(settings.ai.AI_DIMENSIONS))
