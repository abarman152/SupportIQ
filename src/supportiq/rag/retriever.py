"""Similarity search over the Chroma vector store."""

from functools import lru_cache

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.vectorstores import VectorStoreRetriever

from supportiq import config
from supportiq.embeddings import get_embeddings


@lru_cache(maxsize=1)
def get_vectorstore() -> Chroma:
    return Chroma(persist_directory=str(config.VECTOR_DB_DIR), embedding_function=get_embeddings())


@lru_cache(maxsize=1)
def get_retriever() -> VectorStoreRetriever:
    return get_vectorstore().as_retriever()


def fetch_context(question: str) -> list[Document]:
    """
    Retrieve relevant context documents for a question.
    """
    return get_retriever().invoke(question, k=config.RETRIEVAL_K)
