import vectorstore.chroma
from vectorstore.chroma import collection
import os
print("Total stored records:", collection.count())

result = collection.get(
    ids=["5"],
    include=["documents", "metadatas", "embeddings"]
)
#
# for name in dir(collection):
#     print(name)
print(collection.configuration)
# print("Stored text:", result["documents"][0][:200])
# print("Metadata:", result["metadatas"])
# print("Embedding dimensions:", len(result["embeddings"][0]))

# print(result)