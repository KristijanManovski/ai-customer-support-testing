
from pathlib import Path


KNOWLEDGE_BASE_DIR = (
    Path(__file__).resolve().parent.parent / "knowledge_base"
)

CHUNK_SIZE = 180
CHUNK_OVERLAP = 40


def load_documents():
    """Load all Markdown documents from the knowledge base."""

    documents = []

    for file_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.md")):
        content = file_path.read_text(encoding="utf-8").strip()

        if content:
            documents.append({
                "source": file_path.name,
                "content": content
            })

    return documents


def split_into_chunks(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Split text into smaller chunks with overlapping words."""

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between zero and chunk_size.")

    words = text.split()
    chunks = []

    step = chunk_size - overlap

    for start in range(0, len(words), step):
        chunk_words = words[start:start + chunk_size]

        if not chunk_words:
            break

        chunks.append(" ".join(chunk_words))

    return chunks


def load_and_chunk_documents():
    """Load documents and split them into chunks with metadata."""

    documents = load_documents()
    all_chunks = []

    for document in documents:
        chunks = split_into_chunks(document["content"])

        for index, chunk in enumerate(chunks):
            all_chunks.append({
                "source": document["source"],
                "chunk_index": index,
                "text": chunk
            })

    return all_chunks
