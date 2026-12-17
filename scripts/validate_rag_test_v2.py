#!/usr/bin/env python3
"""Validate data/evaluation/rag_test_v2.jsonl.

Checks that every line is a compact JSON object with exactly the fields
question, keywords, reference_answer and category; that field types, categories
and keyword counts are valid; and that no question duplicates (exactly or
nearly) another V2 question or a V1 question.

Usage: python3 scripts/validate_rag_test_v2.py [path/to/rag_test_v2.jsonl]
Exit code 0 when there are no errors; warnings don't fail validation.
"""

import difflib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PATH = ROOT / "data" / "evaluation" / "rag_test_v2.jsonl"
V1_PATH = ROOT / "data" / "evaluation" / "rag_test_v1.jsonl"

REQUIRED_FIELDS = ("question", "keywords", "reference_answer", "category")
CATEGORIES = {
    "direct_fact", "paraphrased", "keyword_heavy", "semantic", "course",
    "faculty", "syllabus", "batch_schedule", "multi_document", "multi_hop",
    "complex", "very_complex", "ambiguous", "unanswerable", "hinglish",
    "comparison", "temporal_version", "access_control",
}
GENERIC_KEYWORDS = {
    "what", "when", "who", "whom", "which", "where", "why", "how", "is", "are",
    "the", "a", "an", "of", "and", "or", "to", "in", "on", "for", "course",
    "can", "do", "does", "i", "my", "me", "learnhub?",
}
MIN_KEYWORDS, MAX_KEYWORDS = 2, 6
NEAR_DUP_ERROR = 0.90  # similarity at or above this is an error
NEAR_DUP_WARN = 0.80   # similarity at or above this is a warning
UNANSWERABLE_PREFIX = "The LearnHub knowledge base does not"


def normalise(text):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", text.lower())).strip()


def similar_pairs(items, threshold):
    """Yield (i, j, ratio) for pairs of (line, text) items at or above threshold."""
    matcher = difflib.SequenceMatcher(autojunk=False)
    for a in range(len(items)):
        ia, ta = items[a]
        matcher.set_seq2(ta)
        for b in range(a + 1, len(items)):
            ib, tb = items[b]
            matcher.set_seq1(tb)
            if matcher.real_quick_ratio() < threshold or matcher.quick_ratio() < threshold:
                continue
            ratio = matcher.ratio()
            if ratio >= threshold:
                yield ia, ib, ratio


def load_v1_questions():
    questions = []
    if not V1_PATH.exists():
        return questions
    with open(V1_PATH, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                questions.append((n, json.loads(line)["question"]))
            except (json.JSONDecodeError, KeyError, TypeError):
                pass
    return questions


def validate(path):
    errors, warnings, records = [], [], []

    raw = path.read_text(encoding="utf-8")
    if raw and not raw.endswith("\n"):
        warnings.append("file does not end with a newline")

    for n, line in enumerate(raw.split("\n"), 1):
        if line == "" and n == raw.count("\n") + 1:
            continue  # trailing newline
        if not line.strip():
            errors.append(f"line {n}: blank line")
            continue
        stripped = line.lstrip()
        if stripped.startswith(("#", "//", "/*")):
            errors.append(f"line {n}: comment lines are not allowed in JSONL")
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {n}: invalid JSON ({exc.msg})")
            continue
        if not isinstance(obj, dict):
            errors.append(f"line {n}: not a JSON object")
            continue

        keys = list(obj.keys())
        missing = [k for k in REQUIRED_FIELDS if k not in obj]
        extra = [k for k in keys if k not in REQUIRED_FIELDS]
        if missing:
            errors.append(f"line {n}: missing field(s) {missing}")
        if extra:
            errors.append(f"line {n}: forbidden extra field(s) {extra}")
        if not missing and not extra and keys != list(REQUIRED_FIELDS):
            warnings.append(f"line {n}: fields not in the order {list(REQUIRED_FIELDS)}")
        if line != json.dumps(obj, ensure_ascii=False, separators=(",", ":")):
            warnings.append(f"line {n}: not in compact JSON form")

        question = obj.get("question")
        keywords = obj.get("keywords")
        answer = obj.get("reference_answer")
        category = obj.get("category")

        if "question" in obj and not isinstance(question, str):
            errors.append(f"line {n}: question must be a string")
        elif isinstance(question, str) and not question.strip():
            errors.append(f"line {n}: empty question")

        if "reference_answer" in obj and not isinstance(answer, str):
            errors.append(f"line {n}: reference_answer must be a string")
        elif isinstance(answer, str) and not answer.strip():
            errors.append(f"line {n}: empty reference_answer")

        if "category" in obj and not isinstance(category, str):
            errors.append(f"line {n}: category must be a string")
        elif isinstance(category, str) and category not in CATEGORIES:
            errors.append(f"line {n}: unknown category {category!r}")

        if "keywords" in obj:
            if not isinstance(keywords, list) or not all(isinstance(k, str) for k in keywords):
                errors.append(f"line {n}: keywords must be an array of strings")
            elif not keywords:
                errors.append(f"line {n}: empty keywords array")
            else:
                if any(not k.strip() for k in keywords):
                    errors.append(f"line {n}: empty keyword string")
                if not MIN_KEYWORDS <= len(keywords) <= MAX_KEYWORDS:
                    errors.append(f"line {n}: {len(keywords)} keywords (expected {MIN_KEYWORDS}-{MAX_KEYWORDS})")
                generic = [k for k in keywords if k.strip().lower() in GENERIC_KEYWORDS]
                if generic:
                    errors.append(f"line {n}: generic keyword(s) {generic}")
                lowered = [k.strip().lower() for k in keywords]
                if len(set(lowered)) != len(lowered):
                    warnings.append(f"line {n}: repeated keyword")

        if category == "unanswerable" and isinstance(answer, str) and not answer.startswith(UNANSWERABLE_PREFIX):
            warnings.append(f"line {n}: unanswerable answer doesn't start with {UNANSWERABLE_PREFIX!r}")
        if category != "unanswerable" and isinstance(answer, str) and answer.startswith(UNANSWERABLE_PREFIX):
            warnings.append(f"line {n}: answerable category uses the refusal wording")

        if isinstance(question, str) and isinstance(category, str):
            records.append((n, question, category))

    # Duplicates within V2
    exact = Counter(normalise(q) for _, q, _ in records)
    exact_dups = {k for k, v in exact.items() if v > 1}
    for n, q, _ in records:
        if normalise(q) in exact_dups:
            errors.append(f"line {n}: exact duplicate question: {q!r}")

    items = [(n, normalise(q)) for n, q, _ in records if normalise(q) not in exact_dups]
    near_errors = near_warnings = 0
    for a, b, ratio in similar_pairs(items, NEAR_DUP_WARN):
        if ratio >= NEAR_DUP_ERROR:
            near_errors += 1
            errors.append(f"lines {a} and {b}: near-duplicate questions (similarity {ratio:.2f})")
        else:
            near_warnings += 1
            warnings.append(f"lines {a} and {b}: similar questions (similarity {ratio:.2f})")

    # Overlap with V1
    v1 = load_v1_questions()
    v1_norm = {normalise(q): n for n, q in v1}
    v1_items = [(n, normalise(q)) for n, q in v1]
    v1_exact = v1_near = 0
    matcher = difflib.SequenceMatcher(autojunk=False)
    for n, q, _ in records:
        nq = normalise(q)
        if nq in v1_norm:
            v1_exact += 1
            errors.append(f"line {n}: copies V1 question (V1 line {v1_norm[nq]}): {q!r}")
            continue
        matcher.set_seq2(nq)
        for vn, vq in v1_items:
            matcher.set_seq1(vq)
            if matcher.real_quick_ratio() < NEAR_DUP_WARN or matcher.quick_ratio() < NEAR_DUP_WARN:
                continue
            ratio = matcher.ratio()
            if ratio >= NEAR_DUP_ERROR:
                v1_near += 1
                errors.append(f"line {n}: near-copy of V1 line {vn} (similarity {ratio:.2f})")
            elif ratio >= NEAR_DUP_WARN:
                v1_near += 1
                warnings.append(f"line {n}: similar to V1 line {vn} (similarity {ratio:.2f})")

    stats = {
        "records": len(records),
        "categories": Counter(c for _, _, c in records),
        "exact_duplicates": sum(v - 1 for v in exact.values() if v > 1),
        "near_duplicate_errors": near_errors,
        "similar_pairs": near_warnings,
        "v1_exact_copies": v1_exact,
        "v1_similar": v1_near,
    }
    return errors, warnings, stats


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH
    if not path.exists():
        print(f"ERROR: {path} not found")
        return 1

    errors, warnings, stats = validate(path)

    print(f"File: {path}")
    print(f"Records: {stats['records']}")
    print("Category distribution:")
    for cat in sorted(CATEGORIES):
        print(f"  {cat:<18} {stats['categories'].get(cat, 0)}")
    print(f"Exact duplicate questions: {stats['exact_duplicates']}")
    print(f"Near-duplicate questions (>= {NEAR_DUP_ERROR:.2f}): {stats['near_duplicate_errors']}")
    print(f"Similar question pairs ({NEAR_DUP_WARN:.2f}-{NEAR_DUP_ERROR:.2f}): {stats['similar_pairs']}")
    print(f"Questions copied from V1: {stats['v1_exact_copies']}")
    print(f"Questions similar to V1 (>= {NEAR_DUP_WARN:.2f}): {stats['v1_similar']}")

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    print(f"\nResult: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
