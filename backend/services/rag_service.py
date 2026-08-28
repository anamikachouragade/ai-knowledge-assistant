from services.embedding_service import generate_query_embedding
from services.vector_store import search_vector_store
from services.llm_service import generate_answer


def answer_question(question: str, top_k: int = 3):

    # 1. Convert question into an embedding
    query_vector = generate_query_embedding(question)

    # 2. Search FAISS
    results = search_vector_store(
        query_vector,
        top_k=top_k
    )

    if not results:
        return {
            "answer": "I could not find relevant information in the uploaded document.",
            "sources": []
        }

    # 3. Build context
    context_parts = []

    for result in results:

        context_parts.append(
            f"""
Document: {result['filename']}
Page: {result['page_number']}

Content:
{result['text']}
"""
        )

    context = "\n\n".join(context_parts)

    # 4. Ask LLM using retrieved context
    answer = generate_answer(
        context=context,
        question=question
    )

    # 5. Prepare source information
    sources = []

    for result in results:

        sources.append({
            "filename": result["filename"],
            "page_number": result["page_number"],
            "chunk_index": result["chunk_index"],
            "distance": result["distance"]
        })

    return {
        "answer": answer,
        "sources": sources
    }