from rag.vector_store import VectorStore
from rag.build_index import build_index
from config import EMBEDDING_MODEL, VECTOR_STORE_PATH

class Retriever:
    def __init__(self):
        self.store = VectorStore(EMBEDDING_MODEL)

        # Try loading index
        loaded = self.store.load(VECTOR_STORE_PATH)

        # Auto-build if missing
        if not loaded:
            build_index()
            self.store.load(VECTOR_STORE_PATH)

    def retrieve(self, query: str):
        return self.store.search(query)
