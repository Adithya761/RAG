
from retrieval.search import retrieve_chunks


query = "Explain Boyce Codd Normal Form with an example."

results = retrieve_chunks(
    query=query,
    top_k=5,
    subject="DBMS",
    unit="IV"
)

print("\n========== FILTERED RETRIEVAL ==========")
sorted(results , key=lambda x: x["distance"], reverse=True)
for index, result in enumerate(results, start=1):
    metadata = result["metadata"]

    print(f"\nResult {index}")
    print("Source:", metadata["source_file"])
    print("Subject:", metadata["subject"])
    print("Unit:", metadata["unit"])
    print("Page:", metadata["page"])
    print("Distance:", round(result["distance"], 4))
    print("Text:", result["text"][:400])

print("\n========================================")
