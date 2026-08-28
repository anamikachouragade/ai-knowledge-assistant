from services.embedding_service import generate_query_embedding
from services.vector_store import search_vector_store


question = "What is the main objective of this document?"

query_vector = generate_query_embedding(question)

results = search_vector_store(
    query_vector,
    top_k=3
)

for result in results:

    print("\n--- RESULT ---")

    print("Document:", result["filename"])
    print("Page:", result["page_number"])
    print("Chunk:", result["chunk_index"])
    print("Distance:", result["distance"])
    print("Text:")
    print(result["text"])