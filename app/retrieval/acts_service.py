import re

from pymilvus import MilvusClient
from app.retrieval.acts_retriever import hybrid_retrieve


COLLECTION_NAME = "legal_bare_acts"

client = MilvusClient(
    uri="http://localhost:19530"
)


# ==========================================
# EXTRACT SECTION NUMBER
# ==========================================

def extract_section_number(query):

    match = re.search(
        r"section\s+(\d+[A-Za-z]*)",
        query,
        re.IGNORECASE
    )

    if match:
        return match.group(1)

    return None


# ==========================================
# EXTRACT ACT NAME
# ==========================================

def extract_act_name(query):

    query = query.lower()

    act_keywords = [
        "advocates",
        "aadhaar",
        "insolvency",
        "tribunals",
        "companies",
        "contract",
        "evidence",
        "arbitration",
        "consumer",
        "criminal",
        "civil",
        "bankruptcy",
        "income tax",
        "gst"
    ]

    for keyword in act_keywords:

        if keyword in query:
            return keyword

    return None


# ==========================================
# METADATA SEARCH
# ==========================================

def metadata_search(
    section_number,
    act_name=None,
    limit=100
):

    try:

        results = client.query(
            collection_name=COLLECTION_NAME,
            filter=f'section_number == "{section_number}"',
            output_fields=[
                "act_name",
                "chapter",
                "section_number",
                "section_title",
                "text",
                "url"
            ],
            limit=limit
        )

        print(
            f"Raw Results Found: {len(results)}"
        )

        # ----------------------------------
        # Filter by Act Name in Python
        # ----------------------------------

        if act_name:

            filtered = []

            for row in results:

                if (
                    act_name.lower()
                    in row["act_name"].lower()
                ):
                    filtered.append(row)

            print(
                f"Filtered Results: {len(filtered)}"
            )

            if filtered:

                filtered.sort(
                    key=lambda x: len(
                        x["act_name"]
                    )
                )

                return filtered

        return results

    except Exception as e:

        print(
            f"Metadata Search Error: {e}"
        )

        return []


# ==========================================
# MAIN SEARCH FUNCTION
# ==========================================

def search_acts(
    query,
    top_k=5
):

    section_number = (
        extract_section_number(query)
    )

    act_name = (
        extract_act_name(query)
    )

    print(
        f"\nSection: {section_number}"
    )

    print(
        f"Act: {act_name}"
    )

    # =====================================
    # METADATA SEARCH
    # =====================================

    if section_number:

        results = metadata_search(
            section_number=section_number,
            act_name=act_name
        )

        if results:

            return {
                "search_type":
                    "metadata",

                "results":
                    results[:top_k]
            }

    # =====================================
    # HYBRID SEARCH FALLBACK
    # =====================================

    print(
        "\nFalling back to Hybrid Search..."
    )

    results = hybrid_retrieve(
        query=query,
        top_k=top_k
    )

    return {
        "search_type":
            "hybrid",

        "results":
            results
    }


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    query = "Section 30 Advocates Act"

    response = search_acts(
        query=query,
        top_k=5
    )

    print(
        f"\nSearch Type: "
        f"{response['search_type']}"
    )

    print("\nResults:\n")

    # --------------------------------------
    # METADATA RESULTS
    # --------------------------------------

    if response["search_type"] == "metadata":

        for i, item in enumerate(
            response["results"],
            start=1
        ):

            print(
                f"Rank: {i}"
            )

            print(
                f"Act: "
                f"{item.get('act_name')}"
            )

            print(
                f"Section: "
                f"{item.get('section_number')}"
            )

            print(
                f"Title: "
                f"{item.get('section_title')}"
            )

            print(
                f"URL: "
                f"{item.get('url')}"
            )

            print(
                f"Text: "
                f"{item.get('text', '')[:500]}"
            )

            print(
                "-" * 100
            )

    # --------------------------------------
    # HYBRID RESULTS
    # --------------------------------------

    else:

        for i, hit in enumerate(
            response["results"],
            start=1
        ):

            entity = hit["entity"]

            print(
                f"Rank: {i}"
            )

            print(
                f"Act: "
                f"{entity.get('act_name')}"
            )

            print(
                f"Section: "
                f"{entity.get('section_number')}"
            )

            print(
                f"Title: "
                f"{entity.get('section_title')}"
            )

            print(
                f"URL: "
                f"{entity.get('url')}"
            )

            print(
                f"Text: "
                f"{entity.get('text', '')[:500]}"
            )

            print(
                "-" * 100
            )