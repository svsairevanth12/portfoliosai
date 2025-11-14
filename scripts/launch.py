#!/usr/bin/env python3
"""Launch script for the context engine."""

import click
import yaml
from pathlib import Path
from src.config import ContextEngineConfig
from src.embedder import Embedder
from src.vector_store import VectorStore
from src.retriever import Retriever
from src.context_assembler import ContextAssembler
from src.memory import ConversationMemory


@click.group()
def cli():
    """Context Engine CLI."""
    pass


@cli.command()
@click.option(
    "--config",
    type=click.Path(exists=True),
    default="config/default.yaml",
    help="Path to configuration file",
)
def init(config):
    """Initialize the context engine."""
    click.echo(f"Initializing context engine with config: {config}")

    cfg = ContextEngineConfig.from_yaml(config)
    click.echo(f"Config loaded: {cfg.to_dict()}")

    embedder = Embedder(model_name=cfg.embedding.model_name)
    click.echo(f"✓ Embedder initialized: {cfg.embedding.model_name}")

    vector_store = VectorStore(
        db_path=cfg.vector_store.db_path,
        collection_name=cfg.vector_store.collection_name,
    )
    click.echo(f"✓ Vector store initialized at {cfg.vector_store.db_path}")

    retriever = Retriever(
        embedder=embedder,
        vector_store=vector_store,
        top_k=cfg.retriever.top_k,
    )
    click.echo(f"✓ Retriever initialized with top_k={cfg.retriever.top_k}")

    context_assembler = ContextAssembler(max_context_length=cfg.retriever.max_context_length)
    click.echo(f"✓ Context assembler initialized")

    memory = ConversationMemory(max_history=10)
    click.echo(f"✓ Memory initialized")

    click.echo("\n✓ Context engine initialized successfully!")


@cli.command()
def check_config():
    """Check the default configuration."""
    config_path = Path("config/default.yaml")
    if not config_path.exists():
        click.echo("✗ Configuration file not found at config/default.yaml")
        return

    with open(config_path) as f:
        config = yaml.safe_load(f)

    click.echo("✓ Configuration loaded successfully!")
    click.echo("\nCurrent Configuration:")
    click.echo(yaml.dump(config, default_flow_style=False))


if __name__ == "__main__":
    cli()
