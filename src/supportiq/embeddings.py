"""The embedding model shared by indexing and retrieval."""

from functools import lru_cache

from langchain_openai import OpenAIEmbeddings

from supportiq import config


@lru_cache(maxsize=1)
def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=config.EMBEDDING_MODEL)
