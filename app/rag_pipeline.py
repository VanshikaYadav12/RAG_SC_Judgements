from app.retrieval.hybrid_retriever import hybrid_retrieve
from app.llm.prompt_builder import build_prompt
from app.llm.answer_generator import generate_answer


def ask_legal_rag(query):

    chunks = hybrid_retrieve(
        query=query,
        top_k=5
    )

    prompt = build_prompt(
        query=query,
        retrieved_chunks=chunks
    )

    answer = generate_answer(
        prompt
    )

    sources = []
    seen = set()

    for chunk in chunks:

        entity = chunk["entity"]

        title = entity.get(
            "title",
            "Unknown Judgment"
        )

        if title not in seen:

            sources.append(
                {
                    "title": title,
                    "court": entity.get("court", ""),
                    "year": entity.get("year", ""),
                    "chunk_id": entity.get("chunk_id", "")
                }
            )

            seen.add(title)

    return {
        "answer": answer,
        "sources": sources
    }