"""Run the evaluation suites against the live RAG pipeline and save each run."""

import json
from collections import defaultdict
from collections.abc import Callable, Iterator
from datetime import datetime

from supportiq import config
from supportiq.evaluation.dataset import TestQuestion, load_tests
from supportiq.evaluation.judge import AnswerEval, judge_answer
from supportiq.evaluation.metrics import RetrievalEval, score_retrieval
from supportiq.ingest.indexer import read_manifest
from supportiq.rag.answer import answer_question
from supportiq.rag.retriever import fetch_context

ProgressCallback = Callable[[float, int], None]


def evaluate_retrieval(test: TestQuestion, k: int = config.NDCG_K) -> RetrievalEval:
    """
    Evaluate retrieval performance for a test question.

    Args:
        test: TestQuestion object containing question and keywords
        k: Number of top documents to score with nDCG (default 10)

    Returns:
        RetrievalEval object with MRR, nDCG, and keyword coverage metrics
    """
    # Retrieve documents using the shared retriever
    retrieved_docs = fetch_context(test.question)
    return score_retrieval(test.keywords, retrieved_docs, k)


def evaluate_answer(test: TestQuestion) -> tuple[AnswerEval, str, list]:
    """
    Evaluate answer quality using LLM-as-a-judge.

    Returns:
        Tuple of (AnswerEval object, generated_answer string, retrieved_docs list)
    """
    # Get RAG response using the shared answer module
    generated_answer, retrieved_docs = answer_question(test.question)
    answer_eval = judge_answer(test.question, generated_answer, test.reference_answer)
    return answer_eval, generated_answer, retrieved_docs


def evaluate_all_retrieval() -> Iterator[tuple[TestQuestion, RetrievalEval, float]]:
    """Evaluate all retrieval tests."""
    tests = load_tests()
    total_tests = len(tests)
    for index, test in enumerate(tests):
        result = evaluate_retrieval(test)
        progress = (index + 1) / total_tests
        yield test, result, progress


def evaluate_all_answers() -> Iterator[tuple[TestQuestion, AnswerEval, float]]:
    """Evaluate all answers to tests."""
    tests = load_tests()
    total_tests = len(tests)
    for index, test in enumerate(tests):
        result = evaluate_answer(test)[0]
        progress = (index + 1) / total_tests
        yield test, result, progress


def _average(values: list[float]) -> float:
    return sum(values) / len(values)


def run_retrieval_suite(progress: ProgressCallback | None = None) -> dict:
    """Evaluate retrieval on every test question; return averages and MRR per category."""
    scores = {"mrr": [], "ndcg": [], "keyword_coverage": []}
    category_mrr = defaultdict(list)
    count = 0
    for test, result, prog_value in evaluate_all_retrieval():
        count += 1
        scores["mrr"].append(result.mrr)
        scores["ndcg"].append(result.ndcg)
        scores["keyword_coverage"].append(result.keyword_coverage)
        category_mrr[test.category].append(result.mrr)
        if progress:
            progress(prog_value, count)

    run = {
        "kind": "retrieval",
        "tests": count,
        "averages": {name: _average(values) for name, values in scores.items()},
        "by_category": {"mrr": {cat: _average(v) for cat, v in category_mrr.items()}},
    }
    run["saved_to"] = save_run(run)
    return run


def run_answer_suite(progress: ProgressCallback | None = None) -> dict:
    """Judge the answer to every test question; return averages and accuracy per category."""
    scores = {"accuracy": [], "completeness": [], "relevance": []}
    category_accuracy = defaultdict(list)
    count = 0
    for test, result, prog_value in evaluate_all_answers():
        count += 1
        scores["accuracy"].append(result.accuracy)
        scores["completeness"].append(result.completeness)
        scores["relevance"].append(result.relevance)
        category_accuracy[test.category].append(result.accuracy)
        if progress:
            progress(prog_value, count)

    run = {
        "kind": "answers",
        "tests": count,
        "averages": {name: _average(values) for name, values in scores.items()},
        "by_category": {"accuracy": {cat: _average(v) for cat, v in category_accuracy.items()}},
    }
    run["saved_to"] = save_run(run)
    return run


def save_run(run: dict) -> str:
    """Write a run to results/runs/ with the settings in effect and the index it used."""
    now = datetime.now()
    record = {
        "run_at": now.isoformat(timespec="seconds"),
        "settings": config.snapshot(),
        "index": read_manifest(),
        "test_set": config.TEST_SET_PATH.relative_to(config.PROJECT_ROOT).as_posix(),
        **run,
    }
    index = record["index"] or {}
    record["index_matches_settings"] = (
        index.get("chunk_size") == config.CHUNK_SIZE and index.get("chunk_overlap") == config.CHUNK_OVERLAP
        if index
        else None
    )
    config.RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    name = f"{now:%Y%m%d-%H%M%S}_{run['kind']}_c{config.CHUNK_SIZE}-{config.CHUNK_OVERLAP}_k{config.RETRIEVAL_K}.json"
    path = config.RESULTS_DIR / name
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return path.relative_to(config.PROJECT_ROOT).as_posix()


def run_single(test_number: int) -> None:
    """Evaluate one test question and print the full details."""
    tests = load_tests()

    if test_number < 0 or test_number >= len(tests):
        raise SystemExit(f"Error: test number must be between 0 and {len(tests) - 1}")

    test = tests[test_number]

    print(f"\n{'=' * 80}")
    print(f"Test #{test_number}")
    print(f"{'=' * 80}")
    print(f"Question: {test.question}")
    print(f"Keywords: {test.keywords}")
    print(f"Category: {test.category}")
    print(f"Reference Answer: {test.reference_answer}")

    print(f"\n{'=' * 80}")
    print("Retrieval Evaluation")
    print(f"{'=' * 80}")

    retrieval_result = evaluate_retrieval(test)

    print(f"MRR: {retrieval_result.mrr:.4f}")
    print(f"nDCG: {retrieval_result.ndcg:.4f}")
    print(f"Keywords Found: {retrieval_result.keywords_found}/{retrieval_result.total_keywords}")
    print(f"Keyword Coverage: {retrieval_result.keyword_coverage:.1f}%")

    print(f"\n{'=' * 80}")
    print("Answer Evaluation")
    print(f"{'=' * 80}")

    answer_result, generated_answer, _ = evaluate_answer(test)

    print(f"\nGenerated Answer:\n{generated_answer}")
    print(f"\nFeedback:\n{answer_result.feedback}")
    print("\nScores:")
    print(f"  Accuracy: {answer_result.accuracy:.2f}/5")
    print(f"  Completeness: {answer_result.completeness:.2f}/5")
    print(f"  Relevance: {answer_result.relevance:.2f}/5")
    print(f"\n{'=' * 80}\n")
