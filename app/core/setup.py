from fastapi import FastAPI

from app.assistant.router import router as assistant_router
from app.core.logging import setup_logging
from app.core.settings import settings


def create_app() -> FastAPI:
    setup_logging()

    app = FastAPI(
        title=settings.app.APP_TITLE,
        version=settings.app.APP_VERSION,
        openapi_url="/openapi.json" if settings.app.IS_DEBUG else None,
    )
    app.include_router(assistant_router)

    return app
