from app.retrieval.acts_service import (
    search_acts
)

from app.retrieval.hybrid_retriever import (
    hybrid_retrieve
)


def unified_retrieve(
    query: str,
    top_k: int = 5
):

    # Bare Acts

    acts_response = search_acts(
        query=query,
        top_k=top_k
    )

    acts_results = acts_response.get(
        "results",
        []
    )

    # Judgments

    judgment_results = hybrid_retrieve(
        query=query,
        top_k=top_k
    )

    return {

        "acts": acts_results,

        "judgments": judgment_results
    }


if __name__ == "__main__":

    result = unified_retrieve(
        query="Section 30 Advocates Act"
    )

    print(result)