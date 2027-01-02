from langchain.embeddings import init_embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.settings import settings

splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.ai.AI_CHUNK_SIZE,
    chunk_overlap=settings.ai.AI_CHUNK_OVERLAP,
)
embeddings = init_embeddings(
    model=settings.ai.AI_EMBEDDING_MODEL,
    provider=settings.ai.AI_EMBEDDING_PROVIDER,
)
