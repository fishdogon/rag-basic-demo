from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(documents: list[dict]) -> list[dict]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    chunks = []

    for doc in documents:
        split_texts = splitter.split_text(doc["content"])
        for idx, chunk in enumerate(split_texts):
            chunks.append({
                "id": f"{doc['source']}_{idx}",
                "source": doc["source"],
                "content": chunk
            })

    return chunks