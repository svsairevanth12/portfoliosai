"""Memory module for managing conversation history."""

from typing import List, Dict, Any
from datetime import datetime


class ConversationMemory:
    """Manages conversation history and context."""

    def __init__(self, max_history: int = 10):
        """Initialize conversation memory.

        Args:
            max_history: Maximum number of messages to keep in memory.
        """
        self.max_history = max_history
        self.history: List[Dict[str, Any]] = []

    def add_message(self, role: str, content: str, metadata: Dict[str, Any] = None) -> None:
        """Add a message to conversation history.

        Args:
            role: Role of the message sender (e.g., 'user', 'assistant').
            content: Message content.
            metadata: Optional metadata associated with the message.
        """
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata or {},
        }
        self.history.append(message)

        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]

    def get_history(self, n_messages: int = None) -> List[Dict[str, Any]]:
        """Get conversation history.

        Args:
            n_messages: Number of recent messages to retrieve. If None, return all.

        Returns:
            List of messages.
        """
        if n_messages is None:
            return self.history
        return self.history[-n_messages:]

    def clear(self) -> None:
        """Clear the conversation history."""
        self.history = []

    def get_context_string(self, n_messages: int = None) -> str:
        """Get conversation history as formatted string for context.

        Args:
            n_messages: Number of recent messages to include.

        Returns:
            Formatted conversation string.
        """
        messages = self.get_history(n_messages)
        context_parts = []
        for msg in messages:
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            context_parts.append(f"{role}: {content}")
        return "\n".join(context_parts)
