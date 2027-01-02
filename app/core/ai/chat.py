from langchain.chat_models import init_chat_model

from app.core.settings import settings

chat_model = init_chat_model(
    model=settings.ai.AI_CHAT_MODEL,
    model_provider=settings.ai.AI_CHAT_PROVIDER,
    api_key=settings.ai.AI_CHAT_API_KEY,
)
