"""
MCP Tools Registration

Registers all tool categories with the MCP server.
"""

from mcp import Server
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..memory import MemoryStore


def register_memory_tools(server: Server, memory_store: "MemoryStore"):
    """Register memory management tools."""

    @server.tool(
        "memory_store",
        "Store information in project memory for future retrieval"
    )
    async def memory_store_tool(
        project_id: str,
        type: str,
        title: str,
        content: str,
        metadata: dict = None
    ) -> str:
        """Store a memory item."""
        memory_id = await memory_store.store_memory(
            project_id=project_id,
            type=type,
            title=title,
            content=content,
            metadata=metadata or {}
        )
        return f"Memory stored successfully with ID: {memory_id}"

    @server.tool(
        "memory_search",
        "Search project memory using semantic similarity"
    )
    async def memory_search_tool(
        project_id: str,
        query: str,
        type: str = None,
        limit: int = 10
    ) -> list:
        """Search memories."""
        memories = await memory_store.search_memories(
            project_id=project_id,
            query=query,
            type=type,
            limit=limit
        )
        return [
            {
                "id": m.id,
                "type": m.type,
                "title": m.title,
                "content": m.content,
                "similarity": m.similarity,
                "created_at": m.created_at.isoformat()
            }
            for m in memories
        ]


def register_task_tools(server: Server, memory_store: "MemoryStore"):
    """Register task orchestration tools."""
    # Placeholder - task tools would be implemented here
    pass


def register_project_tools(server: Server, memory_store: "MemoryStore"):
    """Register project management tools."""

    @server.tool(
        "project_list",
        "List all registered projects"
    )
    async def project_list_tool() -> dict:
        """List projects."""
        active = await memory_store.get_active_project()
        return {
            "active_project": active,
            "message": "Active project retrieved" if active else "No active project"
        }


def register_git_tools(server: Server, memory_store: "MemoryStore"):
    """Register git integration tools."""
    # Placeholder - git tools would be implemented here
    pass


def register_context_tools(server: Server, memory_store: "MemoryStore"):
    """Register context management tools."""
    # Placeholder - context tools would be implemented here
    pass


__all__ = [
    "register_memory_tools",
    "register_task_tools",
    "register_project_tools",
    "register_git_tools",
    "register_context_tools",
]
