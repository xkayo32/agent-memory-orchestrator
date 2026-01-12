"""
Memory Store - SQLite + ChromaDB integration for long-term project memory
"""

import asyncio
import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer


@dataclass
class Memory:
    """Represents a stored memory item."""
    id: str
    project_id: str
    type: str
    title: str
    content: str
    metadata: Dict[str, Any]
    created_at: datetime
    similarity: Optional[float] = None


class MemoryStore:
    """Manages project memory with SQLite (structured) and ChromaDB (semantic search)."""

    def __init__(
        self,
        db_path: Path,
        embedding_model: str,
        chroma_client: chromadb.Client,
        model: SentenceTransformer
    ):
        self.db_path = db_path
        self.embedding_model_name = embedding_model
        self.chroma = chroma_client
        self.model = model
        self.collection = self.chroma.get_or_create_collection(
            name="agent_memory",
            metadata={"hnsw:space": "cosine"}
        )

    @classmethod
    async def create(
        cls,
        memory_dir: Path,
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    ) -> "MemoryStore":
        """Factory method to create and initialize MemoryStore."""

        # Ensure directory exists
        memory_dir.mkdir(parents=True, exist_ok=True)

        # SQLite database path
        db_path = memory_dir / "memory.db"

        # Initialize ChromaDB
        chroma_client = chromadb.Client(Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=str(memory_dir / "chroma")
        ))

        # Load embedding model
        model = SentenceTransformer(embedding_model)

        # Create instance
        store = cls(
            db_path=db_path,
            embedding_model=embedding_model,
            chroma_client=chroma_client,
            model=model
        )

        # Initialize database schema
        await store._init_database()

        return store

    async def _init_database(self):
        """Initialize SQLite database schema."""

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Projects table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                path TEXT NOT NULL,
                git_repo TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                active BOOLEAN DEFAULT 0
            )
        """)

        # Memories table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY,
                project_id TEXT NOT NULL,
                type TEXT NOT NULL,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                metadata TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects (id)
            )
        """)

        # Tasks table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY,
                project_id TEXT NOT NULL,
                description TEXT NOT NULL,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                completed_at TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects (id)
            )
        """)

        # Subtasks table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subtasks (
                id TEXT PRIMARY KEY,
                task_id TEXT NOT NULL,
                role TEXT NOT NULL,
                description TEXT NOT NULL,
                status TEXT DEFAULT 'pending',
                result TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                completed_at TIMESTAMP,
                FOREIGN KEY (task_id) REFERENCES tasks (id)
            )
        """)

        # Git commits index
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS git_commits (
                project_id TEXT NOT NULL,
                commit_hash TEXT NOT NULL,
                message TEXT,
                author TEXT,
                timestamp TIMESTAMP,
                files_changed TEXT,
                PRIMARY KEY (project_id, commit_hash),
                FOREIGN KEY (project_id) REFERENCES projects (id)
            )
        """)

        conn.commit()
        conn.close()

    async def store_memory(
        self,
        project_id: str,
        type: str,
        title: str,
        content: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """Store a memory item with semantic indexing."""

        # Generate ID
        memory_id = f"mem_{int(datetime.now().timestamp() * 1000)}"

        # Store in SQLite
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO memories (id, project_id, type, title, content, metadata)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                memory_id,
                project_id,
                type,
                title,
                content,
                json.dumps(metadata or {})
            )
        )

        conn.commit()
        conn.close()

        # Generate embedding and store in ChromaDB
        combined_text = f"{title}\\n{content}"
        embedding = self.model.encode(combined_text).tolist()

        self.collection.add(
            ids=[memory_id],
            embeddings=[embedding],
            documents=[combined_text],
            metadatas=[{
                "project_id": project_id,
                "type": type,
                "title": title,
                **(metadata or {})
            }]
        )

        return memory_id

    async def search_memories(
        self,
        project_id: str,
        query: str,
        type: Optional[str] = None,
        limit: int = 10
    ) -> List[Memory]:
        """Search memories using semantic similarity."""

        # Generate query embedding
        query_embedding = self.model.encode(query).tolist()

        # Build where filter
        where = {"project_id": project_id}
        if type:
            where["type"] = type

        # Search in ChromaDB
        results = self.collection.query(
            query_embeddings=[query_embedding],
            where=where,
            n_results=limit
        )

        # Fetch full details from SQLite
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        memories = []
        if results["ids"] and results["ids"][0]:
            for idx, memory_id in enumerate(results["ids"][0]):
                cursor.execute(
                    "SELECT * FROM memories WHERE id = ?",
                    (memory_id,)
                )
                row = cursor.fetchone()

                if row:
                    memories.append(Memory(
                        id=row[0],
                        project_id=row[1],
                        type=row[2],
                        title=row[3],
                        content=row[4],
                        metadata=json.loads(row[5] or "{}"),
                        created_at=datetime.fromisoformat(row[6]),
                        similarity=1.0 - results["distances"][0][idx]
                    ))

        conn.close()
        return memories

    async def get_active_project(self) -> Optional[Dict[str, Any]]:
        """Get currently active project."""

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM projects WHERE active = 1 LIMIT 1")
        row = cursor.fetchone()

        conn.close()

        if row:
            return {
                "id": row[0],
                "name": row[1],
                "path": row[2],
                "git_repo": row[3],
                "created_at": row[4]
            }
        return None

    async def set_active_project(self, project_id: str):
        """Set the active project."""

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Deactivate all projects
        cursor.execute("UPDATE projects SET active = 0")

        # Activate target project
        cursor.execute(
            "UPDATE projects SET active = 1 WHERE id = ?",
            (project_id,)
        )

        conn.commit()
        conn.close()

    async def close(self):
        """Cleanup resources."""
        # ChromaDB persists automatically
        pass
