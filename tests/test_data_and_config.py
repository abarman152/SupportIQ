from langchain_core.documents import Document

from supportiq import config
from supportiq.evaluation.dataset import load_tests
from supportiq.ingest.chunker import create_chunks


def test_paths_point_inside_the_project():
    assert config.KNOWLEDGE_BASE_DIR.is_dir()
    assert config.TEST_SET_PATH.is_file()
    for path in (config.KNOWLEDGE_BASE_DIR, config.TEST_SET_PATH, config.VECTOR_DB_DIR, config.RESULTS_DIR):
        assert path.is_relative_to(config.PROJECT_ROOT)


def test_test_set_loads_with_all_fields():
    tests = load_tests()
    assert len(tests) > 0
    assert all(t.question and t.keywords and t.reference_answer and t.category for t in tests)


def test_chunks_respect_configured_size():
    text = "word " * (config.CHUNK_SIZE)  # about 5x the chunk size
    chunks = create_chunks([Document(page_content=text)])
    assert len(chunks) > 1
    assert all(len(c.page_content) <= config.CHUNK_SIZE for c in chunks)
