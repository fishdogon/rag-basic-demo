from app.loader import load_documents
from app.chunker import chunk_documents
from app.retriever import build_vector_store, search_relevant_chunks
from app.generator import generate_answer

def init_rag_pipeline():
    documents = load_documents("docs")
    chunks = chunk_documents(documents)
    build_vector_store(chunks)
    return chunks

def ask_rag(query: str) -> tuple[str, list[dict]]:
    retrieved_chunks = search_relevant_chunks(query, top_k=3)
    answer = generate_answer(query, retrieved_chunks)
    return answer, retrieved_chunks