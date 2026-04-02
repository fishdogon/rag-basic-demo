import chromadb
from pathlib import Path
from app.embedder import embed_texts

DB_PATH = str(Path("storage/chroma_db"))

def build_vector_store(chunks: list[dict]):
    client = chromadb.PersistentClient(path=DB_PATH)
    collection = client.get_or_create_collection(name="rag_demo")

    if chunks:
        ids = [chunk["id"] for chunk in chunks]
        documents = [chunk["content"] for chunk in chunks]
        metadatas = [{"source": chunk["source"]} for chunk in chunks]
        embeddings = embed_texts(documents)

        # 先清空旧数据，避免重复 add
        try:
            existing = collection.get()
            if existing and existing.get("ids"):
                collection.delete(ids=existing["ids"])
        except Exception:
            pass

        collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings
        )

    return collection

def search_relevant_chunks(query: str, top_k: int = 3) -> list[dict]:
    client = chromadb.PersistentClient(path=DB_PATH)
    collection = client.get_or_create_collection(name="rag_demo")

    query_embedding = embed_texts([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    retrieved = []
    for i in range(len(results["ids"][0])):
        retrieved.append({
            "id": results["ids"][0][i],
            "content": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "distance": results["distances"][0][i]
        })

    return retrieved