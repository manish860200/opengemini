import os
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

class VectorStore:
    def __init__(self, model_name: str, dim: int = 384):
        # Load embedding model
        self.model = SentenceTransformer(model_name)

        # Create FAISS index
        self.index = faiss.IndexFlatL2(dim)

        # Store original documents
        self.documents = []

    def add_documents(self, docs: list):
        embeddings = self.model.encode(docs)
        embeddings = np.array(embeddings).astype("float32")

        self.index.add(embeddings)
        self.documents.extend(docs)

    def search(self, query: str, k: int = 3):
        query_embedding = self.model.encode([query])
        query_embedding = np.array(query_embedding).astype("float32")

        _, indices = self.index.search(query_embedding, k)
        return [self.documents[i] for i in indices[0]]

    def save(self, path: str):
        faiss.write_index(self.index, f"{path}.index")
        with open(f"{path}.docs", "wb") as f:
            pickle.dump(self.documents, f)

    def load(self, path: str) -> bool:
        """
        Safe load:
        - Returns False if index does not exist
        - Prevents app crash
        """
        index_path = f"{path}.index"
        docs_path = f"{path}.docs"

        if not os.path.exists(index_path) or not os.path.exists(docs_path):
            return False

        self.index = faiss.read_index(index_path)
        with open(docs_path, "rb") as f:
            self.documents = pickle.load(f)

        return True
