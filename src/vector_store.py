"""Vector store module for managing document embeddings."""

from pathlib import Path
from typing import List, Dict, Optional, Any
import chromadb
from chromadb.config import Settings


class VectorStore:
    """Manages document embeddings using ChromaDB."""

    def __init__(self, db_path: str, collection_name: str = "documents"):
        """Initialize vector store.

        Args:
            db_path: Path to store the ChromaDB database.
            collection_name: Name of the collection to use.
        """
        self.db_path = Path(db_path)
        self.db_path.mkdir(parents=True, exist_ok=True)

        settings = Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=str(self.db_path),
            anonymized_telemetry=False,
        )
        self.client = chromadb.Client(settings)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def add_documents(
        self,
        documents: List[str],
        embeddings: List[List[float]],
        metadatas: Optional[List[Dict[str, Any]]] = None,
        ids: Optional[List[str]] = None,
    ) -> None:
        """Add documents with embeddings to the vector store.

        Args:
            documents: List of document texts.
            embeddings: List of embedding vectors.
            metadatas: Optional list of metadata dictionaries.
            ids: Optional list of document IDs.
        """
        self.collection.add(
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas or [{}] * len(documents),
            ids=ids or [f"doc_{i}" for i in range(len(documents))],
        )
        self.persist()

    def query(self, embedding: List[float], n_results: int = 5) -> Dict[str, Any]:
        """Query the vector store by embedding.

        Args:
            embedding: Query embedding vector.
            n_results: Number of results to return.

        Returns:
            Dictionary containing query results.
        """
        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=n_results,
        )
        return results

    def persist(self) -> None:
        """Persist the vector store to disk."""
        self.client.persist()

    def get_collection_count(self) -> int:
        """Get the number of documents in the collection.

        Returns:
            Number of documents stored.
        """
        return self.collection.count()
