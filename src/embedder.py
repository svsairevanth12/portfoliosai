"""Embedder module for generating embeddings from text."""

from typing import List, Union
from sentence_transformers import SentenceTransformer


class Embedder:
    """Generates embeddings using sentence-transformers."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """Initialize embedder with specified model.

        Args:
            model_name: Name of the sentence-transformers model to use.
        """
        self.model = SentenceTransformer(model_name)
        self.model_name = model_name

    def embed(self, texts: Union[str, List[str]]) -> Union[List[float], List[List[float]]]:
        """Generate embeddings for text(s).

        Args:
            texts: Single text string or list of text strings.

        Returns:
            Single embedding or list of embeddings.
        """
        if isinstance(texts, str):
            return self.model.encode(texts).tolist()
        return self.model.encode(texts).tolist()

    def get_embedding_dimension(self) -> int:
        """Get the dimension of embeddings produced by this model.

        Returns:
            Number of dimensions in embedding vectors.
        """
        return self.model.get_sentence_embedding_dimension()
