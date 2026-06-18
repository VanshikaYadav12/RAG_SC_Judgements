# app/llm/prompt_builder.py

def build_prompt(
    query,
    retrieved_chunks
):

    context_parts = []

    for i, chunk in enumerate(
        retrieved_chunks,
        start=1
    ):

        entity = chunk["entity"]

        context_parts.append(
            f"""
SOURCE {i}

Title:
{entity.get("title", "")}

Court:
{entity.get("court", "")}

Year:
{entity.get("year", "")}

Chunk ID:
{entity.get("chunk_id", "")}

Text:
{entity.get("text", "")}
"""
        )

    context = "\n\n".join(
        context_parts
    )

    prompt = f"""
You are an expert Legal Research Assistant.

You must answer ONLY using the supplied legal context.

Instructions:

1. Use only the retrieved judgments.
2. Do not invent facts.
3. Do not use outside knowledge.
4. If the answer is not available in the context, reply:

"I could not find sufficient information in the retrieved judgments."

5. Provide a clear legal explanation.
6. Mention relevant legal principles.
7. Cite the source judgments used in your answer.

Retrieved Legal Context:

{context}

User Question:

{query}

Output Format:

Answer:
<detailed answer>

Sources Used:
- <Judgment Title>
- <Judgment Title>
- <Judgment Title>
"""

    return prompt