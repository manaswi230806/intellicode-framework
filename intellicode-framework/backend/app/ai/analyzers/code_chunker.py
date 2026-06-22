"""
Code chunker.
Reads source files and splits them into chunks suitable for embedding.
"""
import os
from typing import List, Tuple
from app.utils.logger import logger

IGNORE_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "dist", "build", ".next"}
SUPPORTED_EXTENSIONS = {".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".cs", ".go",
                        ".rb", ".php", ".rs", ".kt", ".swift", ".html", ".css", ".sql", ".md"}
MAX_CHUNK_SIZE = 1500  # characters


def chunk_codebase(root_path: str) -> Tuple[List[str], List[str], List[dict]]:
    """
    Walk the codebase and return (documents, ids, metadatas) for ChromaDB.
    Each chunk is a portion of a file, at most MAX_CHUNK_SIZE characters.
    """
    documents, ids, metadatas = [], [], []

    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".")]
        for fname in filenames:
            ext = os.path.splitext(fname)[1].lower()
            if ext not in SUPPORTED_EXTENSIONS:
                continue
            fpath = os.path.join(dirpath, fname)
            rel = os.path.relpath(fpath, root_path)

            try:
                with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
            except Exception:
                continue

            if not content.strip():
                continue

            # Split into chunks
            chunks = _split_into_chunks(content)
            for idx, chunk in enumerate(chunks):
                chunk_id = f"{rel}::chunk_{idx}"
                documents.append(chunk)
                ids.append(chunk_id)
                metadatas.append({
                    "file": rel,
                    "chunk_index": idx,
                    "extension": ext,
                    "language": _ext_to_lang(ext),
                })

    logger.info(f"Chunked codebase into {len(documents)} segments from {root_path}")
    return documents, ids, metadatas


def _split_into_chunks(content: str) -> List[str]:
    """Split content into overlapping chunks."""
    chunks = []
    lines = content.splitlines(keepends=True)
    current_chunk = ""
    for line in lines:
        if len(current_chunk) + len(line) > MAX_CHUNK_SIZE:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = line
        else:
            current_chunk += line
    if current_chunk:
        chunks.append(current_chunk)
    return chunks


def _ext_to_lang(ext: str) -> str:
    MAP = {".py": "Python", ".js": "JavaScript", ".ts": "TypeScript",
           ".java": "Java", ".go": "Go", ".rs": "Rust", ".rb": "Ruby",
           ".php": "PHP", ".cs": "C#", ".kt": "Kotlin", ".swift": "Swift"}
    return MAP.get(ext, "Other")
