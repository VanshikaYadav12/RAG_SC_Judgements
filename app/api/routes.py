from fastapi import APIRouter
from pydantic import BaseModel

from app.retrieval.unified_retriever import (
    unified_retrieve
)

router = APIRouter()


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5


@router.post("/api/ask")
def ask_question(
    request: QueryRequest
):

    results = unified_retrieve(
        query=request.query,
        top_k=request.top_k
    )

    return {
        "query": request.query,
        "acts": results["acts"],
        "judgments": results["judgments"]
    }