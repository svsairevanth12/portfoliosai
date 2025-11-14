"""Tests for embedder module."""

import pytest
from src.embedder import Embedder


@pytest.fixture
def embedder():
    """Create an embedder instance."""
    return Embedder(model_name="all-MiniLM-L6-v2")


def test_embedder_single_text(embedder):
    """Test embedding a single text."""
    text = "Hello, world!"
    embedding = embedder.embed(text)
    assert isinstance(embedding, list)
    assert len(embedding) == embedder.get_embedding_dimension()


def test_embedder_multiple_texts(embedder):
    """Test embedding multiple texts."""
    texts = ["Hello, world!", "How are you?", "Good morning!"]
    embeddings = embedder.embed(texts)
    assert isinstance(embeddings, list)
    assert len(embeddings) == 3
    assert all(isinstance(e, list) for e in embeddings)


def test_embedder_dimension(embedder):
    """Test getting embedding dimension."""
    dimension = embedder.get_embedding_dimension()
    assert isinstance(dimension, int)
    assert dimension > 0


def test_embedder_consistency(embedder):
    """Test that same text produces same embedding."""
    text = "Test consistency"
    embedding1 = embedder.embed(text)
    embedding2 = embedder.embed(text)
    assert embedding1 == embedding2
