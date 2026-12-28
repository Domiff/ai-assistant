from fastapi import FastAPI

from app.core.logging import get_logger, setup_logging
from app.core.settings import settings

logger = get_logger(__name__)


def create_app() -> FastAPI:
    setup_logging()
    
    app = FastAPI(
        title=settings.app.APP_TITLE,
        version=settings.app.APP_VERSION,
        openapi_url="/openapi.json" if settings.app.IS_DEBUG else None,
    )

    return app
