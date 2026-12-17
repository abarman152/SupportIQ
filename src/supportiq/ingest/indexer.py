"""Embed chunks into the Chroma vector store and record how it was built."""

import json
import os
from datetime import datetime

from langchain_chroma import Chroma
from langchain_core.documents import Document

from supportiq import config
from supportiq.embeddings import get_embeddings
from supportiq.ingest.chunker import create_chunks
from supportiq.ingest.loader import fetch_documents


def create_embeddings(chunks: list[Document], document_count: int | None = None) -> Chroma:
    db_dir = str(config.VECTOR_DB_DIR)
    embeddings = get_embeddings()

    if os.path.exists(db_dir):
        Chroma(persist_directory=db_dir, embedding_function=embeddings).delete_collection()

    vectorstore = Chroma.from_documents(documents=chunks, embedding=embeddings, persist_directory=db_dir)

    collection = vectorstore._collection
    count = collection.count()

    sample_embedding = collection.get(limit=1, include=["embeddings"])["embeddings"][0]
    dimensions = len(sample_embedding)
    print(f"There are {count:,} vectors with {dimensions:,} dimensions in the vector store")

    write_manifest(document_count=document_count, vectors=count, dimensions=dimensions)
    return vectorstore


def write_manifest(document_count: int | None, vectors: int, dimensions: int) -> None:
    """Save the settings the index was built with, so evaluation runs can be traced to them."""
    manifest = {
        "built_at": datetime.now().isoformat(timespec="seconds"),
        "embedding_model": config.EMBEDDING_MODEL,
        "chunk_size": config.CHUNK_SIZE,
        "chunk_overlap": config.CHUNK_OVERLAP,
        "documents": document_count,
        "vectors": vectors,
        "dimensions": dimensions,
    }
    config.INDEX_MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def read_manifest() -> dict | None:
    """The settings the current index was built with, or None if it predates manifests."""
    if config.INDEX_MANIFEST_PATH.exists():
        return json.loads(config.INDEX_MANIFEST_PATH.read_text(encoding="utf-8"))
    return None


def run_ingest() -> Chroma:
    documents = fetch_documents()
    chunks = create_chunks(documents)
    vectorstore = create_embeddings(chunks, document_count=len(documents))
    print("Ingestion complete")
    return vectorstore


if __name__ == "__main__":
    run_ingest()
