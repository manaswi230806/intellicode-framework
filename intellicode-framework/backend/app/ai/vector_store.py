"""
ChromaDB vector store client.
Stores and retrieves code embeddings per project.
"""
import chromadb
from chromadb.utils import embedding_functions
from typing import List, Dict
from app.core.config import settings
from app.utils.logger import logger

_client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)

# Use Gemini embeddings or default sentence transformers
_ef = embedding_functions.DefaultEmbeddingFunction()


def _collection_name(project_id: int) -> str:
    return f"{settings.CHROMA_COLLECTION_PREFIX}_project_{project_id}"


def get_or_create_collection(project_id: int):
    name = _collection_name(project_id)
    return _client.get_or_create_collection(name=name, embedding_function=_ef)


def store_embeddings(project_id: int, documents: List[str], ids: List[str], metadatas: List[Dict]):
    """Store code chunks as embeddings in ChromaDB."""
    collection = get_or_create_collection(project_id)
    # Batch upsert in chunks of 100
    batch_size = 100
    for i in range(0, len(documents), batch_size):
        collection.upsert(
            documents=documents[i:i + batch_size],
            ids=ids[i:i + batch_size],
            metadatas=metadatas[i:i + batch_size],
        )
    logger.info(f"Stored {len(documents)} embeddings for project {project_id}")


def query_context(project_id: int, query: str, n_results: int = 10) -> List[str]:
    """Query ChromaDB for relevant code context."""
    try:
        collection = get_or_create_collection(project_id)
        results = collection.query(query_texts=[query], n_results=min(n_results, collection.count()))
        docs = results.get("documents", [[]])[0]
        return docs
    except Exception as e:
        logger.warning(f"ChromaDB query failed for project {project_id}: {e}")
        return []


def delete_collection(project_id: int):
    """Remove a project's vector collection."""
    name = _collection_name(project_id)
    try:
        _client.delete_collection(name)
        logger.info(f"Deleted ChromaDB collection: {name}")
    except Exception:
        pass
