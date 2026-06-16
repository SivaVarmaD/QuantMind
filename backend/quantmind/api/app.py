from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import (
    CORSMiddleware,
)
from fastapi.responses import (
    JSONResponse,
)

from quantmind.api.routers.health import (
    router as health_router,
)


@asynccontextmanager
async def lifespan(
    app: FastAPI,
):
    """
    Application lifecycle hooks.
    """

    app.state.started = True

    yield

    app.state.started = False


def create_app() -> FastAPI:
    """
    FastAPI application factory.
    """

    app = FastAPI(
        title=(
            "QuantMind API"
        ),
        description=(
            "Multi-Agent Financial "
            "Intelligence Platform"
        ),
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(
        health_router,
    )

    @app.get(
        "/",
        tags=["Root"],
    )
    async def root():

        return {
            "name": (
                "QuantMind API"
            ),
            "version": "1.0.0",
            "docs": "/docs",
            "status": "running",
        }

    @app.exception_handler(
        ValueError,
    )
    async def value_error_handler(
        request,
        exc: ValueError,
    ):

        return JSONResponse(
            status_code=400,
            content={
                "detail": str(
                    exc,
                ),
            },
        )

    @app.exception_handler(
        RuntimeError,
    )
    async def runtime_error_handler(
        request,
        exc: RuntimeError,
    ):

        return JSONResponse(
            status_code=500,
            content={
                "detail": str(
                    exc,
                ),
            },
        )

    return app


app = create_app()
