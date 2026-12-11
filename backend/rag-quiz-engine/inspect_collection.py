
from collections import Counter
from vectorstore.chroma import collection

print("\n========== CHROMADB COLLECTION ==========")

print("Collection name:", collection.name)
print("Total chunks:", collection.count())

# Fetch all stored records (without embeddings initially).
data = collection.get(
    include=["documents", "metadatas"]
)

subjects = Counter()
units = Counter()
documents = Counter()

for metadata in data["metadatas"]:
    subjects[metadata["subject"]] += 1
    units[(metadata["subject"], metadata["unit"])] += 1
    documents[metadata["source_file"]] += 1

print("\n========== SUBJECT DISTRIBUTION ==========")
for subject, count in subjects.items():
    print(f"{subject}: {count}")

print("\n========== UNIT DISTRIBUTION ==========")
for (subject, unit), count in sorted(units.items()):
    print(f"{subject} | Unit {unit}: {count}")

print("\n========== DOCUMENT DISTRIBUTION ==========")
for filename, count in sorted(documents.items()):
    print(f"{filename}: {count}")

print("\n========== SAMPLE RECORDS ==========")

for i in range(min(5, len(data["ids"]))):
    print("\nID:", data["ids"][i])
    print("Metadata:", data["metadatas"][i])
    print("Text:", data["documents"][i][:300], "...")

# Check embedding dimensions separately.
embedding_data = collection.get(
    limit=1,
    include=["embeddings"]
)

if embedding_data["embeddings"] is not None and len(embedding_data["embeddings"]) > 0:
    print("\nEmbedding dimension:", len(embedding_data["embeddings"][0]))

print("\n==========================================")
