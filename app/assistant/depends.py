from typing import Annotated

from fastapi import Depends
from langchain.chat_models import BaseChatModel

from app.core.ai import get_chat_model

ChatModel = Annotated[BaseChatModel, Depends(get_chat_model)]
