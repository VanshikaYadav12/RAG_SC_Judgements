from fastapi import FastAPI

from app.api.routes import router as ask_router

app = FastAPI(
    title="Legal RAG API"
)

app.include_router(
    ask_router
)


@app.get("/")
def root():
    return {
        "message": "Legal RAG Running"
    }