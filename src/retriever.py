"""Retriever module for fetching relevant documents."""

from typing import List, Dict, Any
from .embedder import Embedder
from .vector_store import VectorStore


class Retriever:
    """Retrieves relevant documents from the vector store."""

    def __init__(self, embedder: Embedder, vector_store: VectorStore, top_k: int = 5):
        """Initialize retriever.

        Args:
            embedder: Embedder instance for generating query embeddings.
            vector_store: VectorStore instance for document retrieval.
            top_k: Number of top results to retrieve.
        """
        self.embedder = embedder
        self.vector_store = vector_store
        self.top_k = top_k

    def retrieve(self, query: str) -> List[Dict[str, Any]]:
        """Retrieve relevant documents for a query.

        Args:
            query: Query string.

        Returns:
            List of retrieved documents with metadata.
        """
        query_embedding = self.embedder.embed(query)
        results = self.vector_store.query(query_embedding, n_results=self.top_k)

        retrieved_docs = []
        if results["documents"] and results["documents"][0]:
            for i, doc in enumerate(results["documents"][0]):
                retrieved_docs.append({
                    "document": doc,
                    "distance": results["distances"][0][i] if results.get("distances") else None,
                    "metadata": results["metadatas"][0][i] if results.get("metadatas") else {},
                })

        return retrieved_docs

    def set_top_k(self, top_k: int) -> None:
        """Set the number of results to retrieve.

        Args:
            top_k: Number of top results.
        """
        self.top_k = top_k
