from fastapi import FastAPI

from app.api.routes import (
    router
)

app = FastAPI(
    title="Legal RAG API"
)

app.include_router(
    router,
    prefix="/api",
    tags=["Legal RAG"]
)


@app.get("/")
def root():

    return {
        "message": "Legal RAG Running"
    }