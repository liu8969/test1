from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.infrastructure.persistence.database import engine, Base
from src.interfaces.api.routes import health, documents, editing, conversions, recognitions


def create_app() -> FastAPI:
    app = FastAPI(
        title="DocPlatform",
        description="在线文档编辑与识别平台",
        version="0.1.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router)
    app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
    app.include_router(editing.router, prefix="/api/documents", tags=["editing"])
    app.include_router(conversions.router, prefix="/api/conversions", tags=["conversions"])
    app.include_router(recognitions.router, prefix="/api/recognitions", tags=["recognitions"])

    @app.on_event("startup")
    async def on_startup():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    return app


app = create_app()
