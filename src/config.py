"""Configuration module using Pydantic for validation."""

from pathlib import Path
from typing import Optional
import yaml
from pydantic import BaseModel, Field


class EmbeddingConfig(BaseModel):
    """Configuration for embeddings."""

    model_name: str = Field(default="all-MiniLM-L6-v2", description="Sentence transformer model name")


class VectorStoreConfig(BaseModel):
    """Configuration for vector store."""

    db_path: str = Field(default="./data/vector_db", description="Path to store vector database")
    collection_name: str = Field(default="documents", description="Name of the collection")


class ChunkingConfig(BaseModel):
    """Configuration for document chunking."""

    chunk_size: int = Field(default=512, description="Size of chunks in tokens")
    chunk_overlap: int = Field(default=50, description="Overlap between chunks in tokens")


class RetrieverConfig(BaseModel):
    """Configuration for retriever."""

    top_k: int = Field(default=5, description="Number of top results to retrieve")
    max_context_length: int = Field(default=4096, description="Maximum context window length")


class ContextEngineConfig(BaseModel):
    """Main configuration for context engine."""

    embedding: EmbeddingConfig = Field(default_factory=EmbeddingConfig)
    vector_store: VectorStoreConfig = Field(default_factory=VectorStoreConfig)
    chunking: ChunkingConfig = Field(default_factory=ChunkingConfig)
    retriever: RetrieverConfig = Field(default_factory=RetrieverConfig)

    class Config:
        """Pydantic config."""

        arbitrary_types_allowed = True

    @classmethod
    def from_yaml(cls, config_path: str) -> "ContextEngineConfig":
        """Load configuration from YAML file.

        Args:
            config_path: Path to YAML configuration file.

        Returns:
            ContextEngineConfig instance.
        """
        config_path = Path(config_path)
        if not config_path.exists():
            return cls()

        with open(config_path, "r") as f:
            data = yaml.safe_load(f) or {}

        return cls(**data)

    def to_dict(self) -> dict:
        """Convert configuration to dictionary.

        Returns:
            Configuration as dictionary.
        """
        return self.model_dump()
