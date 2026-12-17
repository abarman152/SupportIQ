"""Single source of truth for paths, models and pipeline settings.

Every module imports its settings from here, so indexing, answering and
evaluation can never disagree about the vector store location or the
embedding model.

The tuning knobs can be overridden per run with environment variables, e.g.
``SUPPORTIQ_CHUNK_SIZE=1000 SUPPORTIQ_RETRIEVAL_K=10 supportiq ingest``.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env", override=True)


def _env_int(name: str, default: int) -> int:
    value = os.getenv(name)
    return int(value) if value else default


# Paths
KNOWLEDGE_BASE_DIR = PROJECT_ROOT / "data" / "learnhub"
TEST_SET_PATH = PROJECT_ROOT / "data" / "evaluation" / "rag_test_v2.jsonl"
VECTOR_DB_DIR = PROJECT_ROOT / "storage" / "vector_db"
INDEX_MANIFEST_PATH = VECTOR_DB_DIR / "supportiq_index.json"
RESULTS_DIR = PROJECT_ROOT / "results" / "runs"

# Models
EMBEDDING_MODEL = "text-embedding-3-large"
LLM_MODEL = "gpt-5.4-nano"
LLM_TEMPERATURE = 0
JUDGE_MODEL = "gpt-5.4-nano"

# Chunking (used by ingest)
CHUNK_SIZE = _env_int("SUPPORTIQ_CHUNK_SIZE", 2500)
CHUNK_OVERLAP = _env_int("SUPPORTIQ_CHUNK_OVERLAP", 200)

# Retrieval (used by answering and evaluation)
RETRIEVAL_K = _env_int("SUPPORTIQ_RETRIEVAL_K", 25)

# Evaluation
NDCG_K = 10


def snapshot() -> dict:
    """The current settings, recorded with every index build and evaluation run."""
    return {
        "embedding_model": EMBEDDING_MODEL,
        "llm_model": LLM_MODEL,
        "judge_model": JUDGE_MODEL,
        "chunk_size": CHUNK_SIZE,
        "chunk_overlap": CHUNK_OVERLAP,
        "retrieval_k": RETRIEVAL_K,
        "ndcg_k": NDCG_K,
    }
