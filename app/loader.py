from pathlib import Path

def load_documents(docs_dir: str = "docs") -> list[dict]:
    docs = []
    docs_path = Path(docs_dir)

    for file_path in docs_path.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        docs.append({
            "source": file_path.name,
            "content": text
        })

    return docs