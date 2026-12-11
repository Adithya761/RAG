import ollama

def generate_embeddings(
    chunks: list[dict],
    model: str = "nomic-embed-text",
    batch_size: int = 32
) -> list[dict]:

    if batch_size <= 0:
        raise ValueError("batch_size must be positive")

    embedded_chunks = []

    for i in range(0, len(chunks), batch_size):

        batch = chunks[i:i + batch_size]

        texts = [chunk["text"] for chunk in batch]

        response = ollama.embed(
            model=model,
            input=texts
        )

        embeddings = response.embeddings

        for chunk, embedding in zip(batch, embeddings):
            embedded_chunks.append({
                **chunk,
                "embedding": embedding
            })

    return embedded_chunks
