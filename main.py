"""main.py — FastAPI application entry point."""

import logging
import os
import traceback
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from api.routes import router as api_router
from core.config import get_settings
from database.session import create_all_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup: create DB tables and log config."""
    settings = get_settings()

    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format="%(levelname)s:%(name)s:%(message)s",
    )
    logger = logging.getLogger("main")

    logger.info("Starting AI Exam Preparation Coach")
    logger.info(
        "Model: %s | Embedding: %s | VectorStore: %s | DB: %s",
        settings.openai_model,
        settings.embedding_model,
        settings.vector_store_type,
        settings.database_url,
    )

    await create_all_tables()
    logger.info("SQLite database initialized successfully.")
    logger.info("Vector store (FAISS) initialized in memory.")

    yield

    logger.info("Shutting down.")


settings = get_settings()

app = FastAPI(
    title="AI Exam Preparation Coach",
    description="RAG + multi-agent exam prep system",
    version="1.0.0",
    lifespan=lifespan,
)

# ---------------------------------------------------------------------------
# CORS — allow all origins in development
# ---------------------------------------------------------------------------
origins = [o.strip() for o in settings.cors_origins.split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Global exception handler
# ---------------------------------------------------------------------------
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logging.getLogger("main").error(
        "Unhandled exception: %s\n%s", exc, traceback.format_exc()
    )
    return JSONResponse(
        status_code=500, content={"detail": "An internal error occurred."}
    )

# ---------------------------------------------------------------------------
# Redirect root → frontend index
# ---------------------------------------------------------------------------
@app.get("/", include_in_schema=False)
async def root_redirect():
    return RedirectResponse(url="/static/index.html")

# ---------------------------------------------------------------------------
# API routes — MUST be registered before static files
# ---------------------------------------------------------------------------
app.include_router(api_router)

# ---------------------------------------------------------------------------
# Serve frontend at /static/
# ---------------------------------------------------------------------------
if os.path.isdir("frontend") and any(
    f.endswith(".html") for f in os.listdir("frontend")
):
    app.mount("/static", StaticFiles(directory="frontend", html=True), name="frontend")
