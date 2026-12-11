
from retrieval.search import retrieve_chunks

query = "How did Walmart predict customer demand during hurricanes?"

results = retrieve_chunks(
    query=query,
    top_k=3
)

print("Query:", query)
print("\nRetrieved chunks:", len(results))

for result in results:

    print("\n" + "=" * 60)

    print("Chunk ID:", result["id"])
    print("Page:", result["metadata"]["page"])
    print("Distance:", result["distance"])

    print("\nRetrieved text:")
    print(result["text"][:500])
