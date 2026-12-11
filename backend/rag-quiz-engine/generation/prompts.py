
def build_rag_prompt(query: str, retrieved_chunks: list[dict]) -> str:

    context = ""

    for i, chunk in enumerate(retrieved_chunks, start=1):
        context += (
            f"\nSource {i} (Page {chunk['metadata']['page']}):\n"
            f"{chunk['text']}\n"
        )

    prompt = f"""
You are an educational assistant.

Answer the user's question using the provided context.

Instructions:
1. Use the provided context as your primary source.
2. Do not invent facts that are not present in the context.
3. If the context does not contain the answer, say so.
4. Explain the answer clearly and accurately.
5. Mention the source page number.

CONTEXT:
{context}

QUESTION:
{query}

ANSWER:
"""

    return prompt
