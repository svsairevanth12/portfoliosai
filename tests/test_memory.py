"""Tests for memory module."""

import pytest
from src.memory import ConversationMemory


@pytest.fixture
def memory():
    """Create a conversation memory instance."""
    return ConversationMemory(max_history=5)


def test_add_message(memory):
    """Test adding a message."""
    memory.add_message("user", "Hello!")
    assert len(memory.history) == 1
    assert memory.history[0]["role"] == "user"
    assert memory.history[0]["content"] == "Hello!"


def test_get_history(memory):
    """Test retrieving history."""
    memory.add_message("user", "Hello!")
    memory.add_message("assistant", "Hi there!")
    history = memory.get_history()
    assert len(history) == 2


def test_max_history(memory):
    """Test max history limit."""
    for i in range(10):
        memory.add_message("user", f"Message {i}")
    assert len(memory.history) == 5


def test_clear_history(memory):
    """Test clearing history."""
    memory.add_message("user", "Hello!")
    memory.add_message("assistant", "Hi!")
    memory.clear()
    assert len(memory.history) == 0


def test_get_context_string(memory):
    """Test getting context as string."""
    memory.add_message("user", "Question?")
    memory.add_message("assistant", "Answer!")
    context = memory.get_context_string()
    assert "user: Question?" in context
    assert "assistant: Answer!" in context
