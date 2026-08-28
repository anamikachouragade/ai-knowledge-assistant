import json
from pathlib import Path

import faiss
import numpy as np


VECTOR_DB_DIR = Path("vector_store")
VECTOR_DB_DIR.mkdir(exist_ok=True)

INDEX_PATH = VECTOR_DB_DIR / "faiss.index"
METADATA_PATH = VECTOR_DB_DIR / "metadata.json"


def create_faiss_index(vectors):
    """
    Create a FAISS index from embedding vectors.
    """

    vectors = np.array(vectors, dtype="float32")

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(vectors)

    return index


def save_vector_store(index, metadata):
    """
    Save FAISS index and chunk metadata to disk.
    """

    faiss.write_index(index, str(INDEX_PATH))

    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(metadata, file, ensure_ascii=False, indent=2)


def load_vector_store():
    """
    Load the FAISS index and metadata from disk.
    """

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        return None, None

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    return index, metadata


def search_vector_store(query_vector, top_k=3):
    """
    Search FAISS for the most similar chunks.
    """

    index, metadata = load_vector_store()

    if index is None:
        raise ValueError("Vector store does not exist.")

    query_vector = np.array(
        [query_vector],
        dtype="float32"
    )

    distances, indices = index.search(
        query_vector,
        top_k
    )

    results = []

    for distance, index_position in zip(
        distances[0],
        indices[0]
    ):

        if index_position == -1:
            continue

        result = metadata[index_position].copy()

        result["distance"] = float(distance)

        results.append(result)

    return results
