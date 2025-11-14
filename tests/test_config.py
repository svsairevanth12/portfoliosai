"""Tests for configuration module."""

import pytest
from src.config import ContextEngineConfig, EmbeddingConfig, VectorStoreConfig


def test_embedding_config_defaults():
    """Test default embedding configuration."""
    config = EmbeddingConfig()
    assert config.model_name == "all-MiniLM-L6-v2"


def test_vector_store_config_defaults():
    """Test default vector store configuration."""
    config = VectorStoreConfig()
    assert config.db_path == "./data/vector_db"
    assert config.collection_name == "documents"


def test_context_engine_config_defaults():
    """Test default context engine configuration."""
    config = ContextEngineConfig()
    assert config.embedding.model_name == "all-MiniLM-L6-v2"
    assert config.vector_store.db_path == "./data/vector_db"
    assert config.chunking.chunk_size == 512
    assert config.retriever.top_k == 5


def test_context_engine_config_to_dict():
    """Test converting configuration to dictionary."""
    config = ContextEngineConfig()
    config_dict = config.to_dict()
    assert isinstance(config_dict, dict)
    assert "embedding" in config_dict
    assert "vector_store" in config_dict
    assert "chunking" in config_dict
    assert "retriever" in config_dict
