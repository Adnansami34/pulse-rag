"""Step 2: Embed chunks and store them in a local Chroma vector database."""
import chromadb
from chromadb.utils import embedding_functions

client = chromadb.PersistentClient(path="chroma_db")
embedder = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="BAAI/bge-small-en-v1.5"  # small, fast, runs on CPU
)
collection = client.get_or_create_collection("records", embedding_function=embedder)


def add_chunks(chunks: list[dict]) -> None:
    if not chunks:
        return
    collection.upsert(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        metadatas=[c["metadata"] for c in chunks],
    )


def search(query: str, patient_id: str, k: int = 5) -> list[dict]:
    """Semantic search, restricted to one patient's records."""
    res = collection.query(
        query_texts=[query],
        n_results=k,
        where={"patient_id": patient_id},  # never mix patients
    )
    return [
        {"text": doc, **meta, "distance": dist}
        for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0])
    ]
