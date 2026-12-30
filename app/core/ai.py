from functools import cache

from langchain.chat_models import init_chat_model
from langchain.embeddings import Embeddings, init_embeddings
from langchain_core.language_models import BaseChatModel

from app.core.settings import settings


@cache
def get_embedding_model() -> Embeddings:
    return init_embeddings(
        model=settings.ai.AI_EMBEDDING_MODEL,
        provider=settings.ai.AI_EMBEDDING_PROVIDER,
    )


@cache
def get_chat_model() -> BaseChatModel:
    return init_chat_model(
        model=settings.ai.AI_CHAT_MODEL,
        model_provider=settings.ai.AI_CHAT_PROVIDER,
        api_key=settings.ai.AI_CHAT_API_KEY,
    )
