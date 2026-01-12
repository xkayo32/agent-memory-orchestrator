"""
Agent Memory Orchestrator MCP Server

Provides long-term memory, task orchestration, and git integration tools
via Model Context Protocol (MCP).
"""

import asyncio
import logging
import os
from pathlib import Path

from mcp import Server
from mcp.server import stdio_server
from dotenv import load_dotenv

from .tools import (
    register_memory_tools,
    register_task_tools,
    register_project_tools,
    register_git_tools,
    register_context_tools,
)
from .memory import MemoryStore

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """Main entry point for MCP server."""

    # Get configuration from environment
    memory_dir = os.getenv("MEMORY_DIR", "./.claude/agent-memory")
    embedding_model = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    logger.info(f"Initializing Agent Memory Orchestrator MCP Server")
    logger.info(f"Memory directory: {memory_dir}")
    logger.info(f"Embedding model: {embedding_model}")

    # Initialize memory store
    memory_store = await MemoryStore.create(
        memory_dir=Path(memory_dir),
        embedding_model=embedding_model
    )

    # Create MCP server
    server = Server("agent-memory-orchestrator")

    # Register tool categories
    register_memory_tools(server, memory_store)
    register_task_tools(server, memory_store)
    register_project_tools(server, memory_store)
    register_git_tools(server, memory_store)
    register_context_tools(server, memory_store)

    logger.info("All tools registered successfully")

    # Run server
    async with stdio_server() as (read_stream, write_stream):
        logger.info("MCP Server running via stdio")
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Server shutdown requested")
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        raise
