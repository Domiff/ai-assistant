from pgvector.sqlalchemy import Vector
from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base
from app.core.settings import settings
from app.rag.types import VectorType


class Chunk(Base):
    __tablename__ = "chunks"

    content: Mapped[str] = mapped_column(Text)
    embedding: Mapped[VectorType] = mapped_column(Vector(settings.ai.AI_DIMENSIONS))
