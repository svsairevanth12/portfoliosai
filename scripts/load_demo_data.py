#!/usr/bin/env python3
"""Script to load demo data into the context engine."""

import json
from pathlib import Path
from src.config import ContextEngineConfig
from src.embedder import Embedder
from src.vector_store import VectorStore


def load_demo_data():
    """Load demo data into the vector store."""
    config = ContextEngineConfig.from_yaml("config/default.yaml")

    embedder = Embedder(model_name=config.embedding.model_name)
    vector_store = VectorStore(
        db_path=config.vector_store.db_path,
        collection_name=config.vector_store.collection_name,
    )

    demo_data_dir = Path("demo_data")

    # Load sample documentation
    docs_path = demo_data_dir / "sample_docs.md"
    if docs_path.exists():
        with open(docs_path, "r") as f:
            docs_content = f.read()

        chunks = [chunk.strip() for chunk in docs_content.split("\n\n") if chunk.strip()]

        embeddings = embedder.embed(chunks)
        vector_store.add_documents(
            documents=chunks,
            embeddings=embeddings,
            metadatas=[{"source": "sample_docs.md", "type": "documentation"} for _ in chunks],
        )
        print(f"✓ Loaded {len(chunks)} chunks from sample_docs.md")

    # Load sample code
    code_path = demo_data_dir / "sample_code.py"
    if code_path.exists():
        with open(code_path, "r") as f:
            code_content = f.read()

        chunks = [chunk.strip() for chunk in code_content.split("\n\n") if chunk.strip()]

        embeddings = embedder.embed(chunks)
        vector_store.add_documents(
            documents=chunks,
            embeddings=embeddings,
            metadatas=[{"source": "sample_code.py", "type": "code"} for _ in chunks],
        )
        print(f"✓ Loaded {len(chunks)} chunks from sample_code.py")

    print(f"\n✓ Total documents in store: {vector_store.get_collection_count()}")


if __name__ == "__main__":
    load_demo_data()
