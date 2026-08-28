from langchain_huggingface import HuggingFaceEmbeddings


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


embeddings = HuggingFaceEmbeddings(
    model_name=MODEL_NAME
)


def generate_embeddings(texts: list[str]):
    """
    Generate embeddings for a list of text chunks.
    """

    return embeddings.embed_documents(texts)


def generate_query_embedding(text: str):
    """
    Generate an embedding for a user query.
    """

    return embeddings.embed_query(text)


if __name__ == "__main__":

    texts = [
        "What is machine learning?",
        "Machine learning allows computers to learn from data."
    ]

    vectors = generate_embeddings(texts)

    print("Number of vectors:", len(vectors))
    print("Vector dimension:", len(vectors[0]))
    print("First 5 values:", vectors[0][:5])