from rag.loader import load_documents
from rag.splitter import split_text
from rag.vector_store import VectorStore
from config import EMBEDDING_MODEL, VECTOR_STORE_PATH

def build_index():
    print("🔨 Building FAISS index...")

    text = load_documents("rag/documents.txt")
    chunks = split_text(text)

    store = VectorStore(EMBEDDING_MODEL)
    store.add_documents(chunks)
    store.save(VECTOR_STORE_PATH)

    print("✅ FAISS index built successfully")

if __name__ == "__main__":
    build_index()
