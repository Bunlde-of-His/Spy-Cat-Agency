from fastapi import FastAPI
from app.core.config import settings
from app.db.session import init_db
from app.api.routers import api_router


def create_app() -> FastAPI:
    """
    Application factory.
    Follows the SRP principle—only assembly and configuration of FastAPI.
    """
    app = FastAPI(
        title=settings.APP_NAME,
        version="1.0.0",
        description="Spy Cat Agency — Manage spy cats, missions, and targets.",
    )

    app.include_router(api_router)

    @app.on_event("startup")
    def on_startup():
        init_db()

    return app


app = create_app()
