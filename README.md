# Context Engine

A Retrieval-Augmented Generation (RAG) system for code understanding and documentation. This project provides a modular architecture for embedding, storing, and retrieving contextual information to augment language model responses.

## Features

- **Document Embeddings**: Uses sentence-transformers for semantic embeddings
- **Vector Storage**: ChromaDB for efficient document retrieval
- **Context Assembly**: Intelligent context building from retrieved documents
- **Conversation Memory**: Manages conversation history for coherent interactions
- **Configuration Management**: YAML-based configuration with Pydantic validation
- **CLI Interface**: Easy-to-use command-line interface

## Project Structure

```
context-engine/
├── src/                      # Core modules
│   ├── __init__.py
│   ├── embedder.py           # Text embedding generation
│   ├── vector_store.py       # Vector database management
│   ├── retriever.py          # Document retrieval
│   ├── context_assembler.py  # Context building
│   ├── memory.py             # Conversation memory
│   └── config.py             # Configuration management
├── config/                   # Configuration files
│   └── default.yaml          # Default configuration
├── tests/                    # Test suite
├── demo_data/                # Sample data for testing
│   ├── sample_code.py
│   ├── sample_docs.md
│   └── conversation_example.json
├── scripts/                  # Utility scripts
│   ├── launch.py             # Initialization and CLI
│   └── load_demo_data.py     # Demo data loader
├── pyproject.toml            # Project configuration and dependencies
├── README.md                 # This file
└── .gitignore                # Git ignore rules
```

## Quick Start

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd context-engine
   ```

2. **Install dependencies**:
   ```bash
   pip install -e .
   ```

   For development with testing tools:
   ```bash
   pip install -e ".[dev]"
   ```

### Basic Usage

1. **Initialize the engine**:
   ```bash
   python scripts/launch.py init
   ```

2. **Load demo data** (optional):
   ```bash
   python scripts/load_demo_data.py
   ```

3. **Use the modules in your code**:

   ```python
   from src.config import ContextEngineConfig
   from src.embedder import Embedder
   from src.vector_store import VectorStore
   from src.retriever import Retriever
   from src.context_assembler import ContextAssembler
   from src.memory import ConversationMemory

   # Load configuration
   config = ContextEngineConfig.from_yaml("config/default.yaml")

   # Initialize components
   embedder = Embedder(model_name=config.embedding.model_name)
   vector_store = VectorStore(db_path=config.vector_store.db_path)
   retriever = Retriever(embedder, vector_store, top_k=config.retriever.top_k)
   assembler = ContextAssembler(max_context_length=config.retriever.max_context_length)
   memory = ConversationMemory(max_history=10)

   # Retrieve relevant documents
   query = "How do I authenticate?"
   docs = retriever.retrieve(query)

   # Assemble context
   context = assembler.assemble(docs)

   # Store conversation
   memory.add_message("user", query)
   memory.add_message("assistant", "Authentication instructions...")
   ```

## Configuration

The default configuration is in `config/default.yaml`:

```yaml
embedding:
  model_name: "all-MiniLM-L6-v2"  # Lightweight embedding model

vector_store:
  db_path: "./data/vector_db"    # Vector database location
  collection_name: "documents"   # Collection name

chunking:
  chunk_size: 512               # Chunk size in tokens
  chunk_overlap: 50             # Overlap between chunks

retriever:
  top_k: 5                      # Number of results to retrieve
  max_context_length: 4096      # Maximum context window
```

You can override these settings by creating a `config/local.yaml` file or by programmatically modifying the configuration objects.

## Modules

### Embedder
Generates semantic embeddings using sentence-transformers.

```python
embedder = Embedder(model_name="all-MiniLM-L6-v2")
embedding = embedder.embed("Your text here")
```

### VectorStore
Manages document embeddings using ChromaDB.

```python
vector_store = VectorStore(db_path="./data/vector_db")
vector_store.add_documents(
    documents=["doc1", "doc2"],
    embeddings=[embedding1, embedding2],
    metadatas=[{"source": "file1"}, {"source": "file2"}]
)
```

### Retriever
Retrieves relevant documents based on semantic similarity.

```python
retriever = Retriever(embedder, vector_store, top_k=5)
results = retriever.retrieve("query text")
```

### ContextAssembler
Assembles context from retrieved documents.

```python
assembler = ContextAssembler(max_context_length=4096)
context = assembler.assemble(retrieved_docs)
```

### ConversationMemory
Manages conversation history.

```python
memory = ConversationMemory(max_history=10)
memory.add_message("user", "Question?")
memory.add_message("assistant", "Answer...")
history = memory.get_history()
```

## Testing

Run the test suite:

```bash
pytest
```

With coverage:

```bash
pytest --cov=src
```

## Development

### Code Style

This project uses:
- **Black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **mypy** for type checking

Install development dependencies:

```bash
pip install -e ".[dev]"
```

### Running Checks

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint
flake8 src/ tests/

# Type check
mypy src/
```

## Dependencies

### Core
- **sentence-transformers**: Semantic embeddings
- **chromadb**: Vector database
- **faiss-cpu**: Alternative vector similarity search
- **langchain**: Document chunking and retrieval utilities
- **pydantic**: Configuration validation
- **pyyaml**: YAML configuration
- **click**: CLI framework

### Development
- **pytest**: Testing framework
- **pytest-cov**: Coverage reporting
- **black**: Code formatter
- **isort**: Import organizer
- **flake8**: Linter
- **mypy**: Type checker

## License

MIT

## Support

For issues or questions, please open an issue in the repository.
