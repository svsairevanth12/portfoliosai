"""Context assembler module for building context from retrieved documents."""

from typing import List, Dict, Any


class ContextAssembler:
    """Assembles context from retrieved documents."""

    def __init__(self, max_context_length: int = 4096):
        """Initialize context assembler.

        Args:
            max_context_length: Maximum length of assembled context.
        """
        self.max_context_length = max_context_length

    def assemble(self, retrieved_docs: List[Dict[str, Any]]) -> str:
        """Assemble context from retrieved documents.

        Args:
            retrieved_docs: List of retrieved documents with metadata.

        Returns:
            Assembled context string.
        """
        context_parts = []
        total_length = 0

        for doc in retrieved_docs:
            doc_text = doc.get("document", "")
            doc_length = len(doc_text)

            if total_length + doc_length > self.max_context_length:
                break

            metadata = doc.get("metadata", {})
            if metadata:
                doc_with_metadata = f"[{metadata}]\n{doc_text}"
            else:
                doc_with_metadata = doc_text

            context_parts.append(doc_with_metadata)
            total_length += doc_length

        return "\n\n".join(context_parts)

    def set_max_context_length(self, length: int) -> None:
        """Set the maximum context length.

        Args:
            length: Maximum length in characters.
        """
        self.max_context_length = length
