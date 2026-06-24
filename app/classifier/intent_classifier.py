import re


def classify_intent(query: str):

    query = query.lower().strip()

    # ==================================
    # Section Queries
    # ==================================

    if re.search(
        r"section\s+\d+[a-z]*",
        query
    ):
        return "bare_act"

    # ==================================
    # Bare Act Terms
    # ==================================

    bare_act_terms = [

        "aadhaar",
        "advocate",
        "advocates",
        "bar council",
        "legal practitioner",
        "insolvency",
        "arbitration",
        "consumer",
        "contract",
        "evidence",
        "ipc",
        "crpc",
        "cpc",
        "gst",
        "income tax"
    ]

    for term in bare_act_terms:

        if term in query:
            return "bare_act"

    # ==================================
    # Judgment Terms
    # ==================================

    judgment_terms = [

        "judgment",
        "judgement",
        "case",
        "held",
        "ruling",
        "decision",
        "precedent",
        "petitioner",
        "respondent",
        "bench",
        "supreme court",
        "high court"
    ]

    for term in judgment_terms:

        if term in query:
            return "judgment"

    # ==================================
    # Default
    # ==================================

    return "judgment"


if __name__ == "__main__":

    test_queries = [

        "Section 30 Advocates Act",
        "What is Aadhaar Number?",
        "Section 138 NI Act",
        "Kesavananda Bharati case",
        "What did Supreme Court hold about Article 21?"
    ]

    for query in test_queries:

        print(f"\nQuery: {query}")
        print(
            f"Intent: {classify_intent(query)}"
        )