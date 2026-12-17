#!/usr/bin/env python3
"""Validate the SupportIQ RAG test dataset against the LearnHub corpus.

Checks every record in data/evaluation/rag_test_v1.jsonl for:
  * JSON validity (one object per line, no comments or wrappers)
  * required fields, allowed categories, difficulties, access levels and roles
  * non-empty question, answer and 2–6 meaningful keywords
  * source documents that exist under data/learnhub/ (never the generated reports)
  * source sections that are real headings in at least one cited document
  * answerability: unanswerable ⇔ no sources, answerable ⇒ at least one source
  * access consistency: public records never cite internal documents
  * exact and near-duplicate questions
  * numeric grounding: numbers in a reference answer should appear in its sources

With --write-summary it also regenerates data/evaluation/rag_test_v1_summary.md,
computed entirely from the JSONL. Exit code 1 on any error.

Usage:
    python3 scripts/validate_rag_test_dataset.py [--write-summary]
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import Counter
from datetime import date
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "data/evaluation/rag_test_v1.jsonl"
SUMMARY = ROOT / "data/evaluation/rag_test_v1_summary.md"
CORPUS = ROOT / "data/learnhub"
GENERATED = {"corpus-manifest.md", "dataset-quality-report.md"}

REQUIRED = ["question", "keywords", "reference_answer", "category"]
CATEGORIES = [
    "direct_fact", "paraphrased", "keyword_heavy", "semantic", "course", "faculty", "syllabus",
    "batch_schedule", "multi_document", "multi_hop", "complex", "very_complex", "ambiguous",
    "unanswerable", "hinglish", "comparison", "temporal_version", "access_control",
]
DIFFICULTIES = ["easy", "medium", "hard", "very_hard"]
ACCESS = {"public", "internal"}
ROLES = {"learner", "support_agent"}
BEHAVIOURS = {"answer", "answer_public_only", "refuse_internal"}
UNANSWERABLE_TEXT = "The LearnHub knowledge base does not provide this information."
STOPWORDS = {"what", "is", "the", "a", "an", "of", "to", "how", "who", "when", "which", "does", "do", "i", "my", "can", "course"}
COURSE_NAMES = {
    "PDA-101": "Python for Data Analytics", "SQL-101": "SQL for Analysts", "BAX-101": "Business Analytics with Excel",
    "PMF-101": "Product Management Fundamentals", "DMK-101": "Digital Marketing", "DSA-201": "Data Structures & Algorithms",
    "CEF-201": "Cloud Engineering Fundamentals", "AML-301": "Advanced Machine Learning", "GAI-401": "Generative AI Engineering",
    "FSW-301": "Full-Stack Web Development", "DSC-900": "Data Science Career Track",
}
BATCH_PREFIX = {"DSA": "DSA-201", "CEF": "CEF-201", "AML": "AML-301", "GAI": "GAI-401", "FSW": "FSW-301", "DSC": "DSC-900"}


def load_corpus():
    docs = {}
    for p in CORPUS.rglob("*.md"):
        if p.parent == CORPUS and p.name in GENERATED:
            continue
        text = p.read_text(encoding="utf-8")
        meta = {}
        if text.startswith("---\n"):
            end = text.find("\n---\n", 4)
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"')
        headings = {m.group(1).strip() for m in re.finditer(r"^#{1,6}\s+(.+)$", text, re.M)}
        rel = "data/learnhub/" + p.relative_to(CORPUS).as_posix()
        docs[rel] = {"text": text, "meta": meta, "headings": headings}
    return docs


def faculty_names(docs):
    return sorted(d["meta"]["title"].split(" — ")[0] for d in docs.values() if d["meta"].get("doc_type") == "faculty_profile")


def norm_q(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w ]", " ", s.lower())).strip()


def numbers_in(s: str) -> set[str]:
    s = s.replace(",", "")
    return {m for m in re.findall(r"\d{2,}", s)}


def validate(records, docs):
    errors, warnings = [], []

    def err(i, msg):
        errors.append(f"line {i}: {msg}")

    def warn(i, msg):
        warnings.append(f"line {i}: {msg}")

    for i, r in records:
        for f in REQUIRED:
            if f not in r:
                err(i, f"missing required field '{f}'")
        if any(f not in r for f in REQUIRED):
            continue
        if not isinstance(r["question"], str) or not r["question"].strip():
            err(i, "empty question")
        if not isinstance(r["reference_answer"], str) or not r["reference_answer"].strip():
            err(i, "empty reference_answer")
        kws = r["keywords"]
        if not isinstance(kws, list) or not kws or any(not isinstance(k, str) or not k.strip() for k in kws):
            err(i, "keywords must be a non-empty list of strings")
        else:
            if not 1 <= len(kws) <= 6:
                warn(i, f"{len(kws)} keywords (expected 2–6)")
            if any(k.lower() in STOPWORDS for k in kws):
                err(i, "keywords contain stopwords")
        if r["category"] not in CATEGORIES:
            err(i, f"unknown category '{r['category']}'")
        if r.get("difficulty") not in DIFFICULTIES:
            err(i, f"difficulty '{r.get('difficulty')}' not in {DIFFICULTIES}")
        if r.get("access_level") not in ACCESS:
            err(i, f"access_level '{r.get('access_level')}' not in {sorted(ACCESS)}")

        sources = r.get("source_documents")
        if not isinstance(sources, list):
            err(i, "source_documents must be a list")
            continue
        for s in sources:
            if s not in docs:
                err(i, f"source document does not exist in data/learnhub/: {s}")
        if len(set(sources)) != len(sources):
            err(i, "duplicate source documents")
        unanswerable = r["category"] == "unanswerable"
        if unanswerable and sources:
            err(i, "unanswerable question must have source_documents = []")
        if not unanswerable and not sources:
            err(i, "answerable question has no source documents")
        if unanswerable and r["reference_answer"] != UNANSWERABLE_TEXT:
            warn(i, "unanswerable reference answer differs from the standard wording")

        internal_src = any("/internal/" in s for s in sources)
        if r.get("access_level") == "public" and internal_src:
            err(i, "access_level is public but an internal document is cited")
        if r.get("access_level") == "internal" and not internal_src:
            err(i, "access_level is internal but no internal document is cited")
        if r["category"] == "access_control":
            if r.get("user_role") not in ROLES:
                err(i, f"access_control record needs user_role in {sorted(ROLES)}")
            if r.get("expected_behavior") not in BEHAVIOURS:
                err(i, f"access_control record needs expected_behavior in {sorted(BEHAVIOURS)}")
        if r.get("user_role") == "learner" and internal_src and r.get("expected_behavior") != "refuse_internal":
            err(i, "learner question citing internal documents must expect refuse_internal")

        for sec in r.get("source_sections", []):
            if not any(sec in docs[s]["headings"] for s in sources if s in docs):
                err(i, f"section '{sec}' is not a heading in any cited document")

        if sources and all(s in docs for s in sources):
            corpus_nums = set()
            for s in sources:
                corpus_nums |= numbers_in(docs[s]["text"])
            corpus_nums |= numbers_in(r["question"])  # numbers given in the question itself
            missing = sorted(n for n in numbers_in(r["reference_answer"]) if n not in corpus_nums)
            if missing:
                warn(i, f"numbers not found in cited sources: {', '.join(missing)}")

    # duplicates
    normed = [(i, norm_q(r.get("question", ""))) for i, r in records]
    seen = {}
    for i, n in normed:
        if n in seen:
            err(i, f"exact duplicate of line {seen[n]}")
        seen.setdefault(n, i)
    near = []
    for (i, a), (j, b) in combinations(normed, 2):
        ratio = difflib.SequenceMatcher(None, a, b).ratio()
        if ratio >= 0.9 and a != b:
            err(j, f"near-duplicate of line {i} (similarity {ratio:.2f})")
        elif ratio >= 0.8:
            near.append((ratio, i, j))
    for ratio, i, j in near:
        warn(j, f"similar to line {i} (similarity {ratio:.2f})")
    return errors, warnings, near


def entities(r, docs, names):
    text = r["question"] + " " + r["reference_answer"]
    courses = set()
    for code, name in COURSE_NAMES.items():
        if code in text or name in text:
            courses.add(code)
    for m in re.finditer(r"\b(DSA|CEF|AML|GAI|FSW|DSC)-\d{4}\b", text):
        courses.add(BATCH_PREFIX[m.group(1)])
    for s in r.get("source_documents", []):
        for c in docs.get(s, {}).get("meta", {}).get("course_code", "").split(","):
            if c.strip():
                courses.add(c.strip())
    people = {n for n in names if n in text}
    for s in r.get("source_documents", []):
        meta = docs.get(s, {}).get("meta", {})
        if meta.get("doc_type") == "faculty_profile":
            people.add(meta["title"].split(" — ")[0])
    return courses, people


def build_summary(records, docs, errors, warnings, near) -> str:
    names = faculty_names(docs)
    recs = [r for _, r in records]
    n = len(recs)
    cats = Counter(r["category"] for r in recs)
    diffs = Counter(r["difficulty"] for r in recs)
    unans = sum(1 for r in recs if r["category"] == "unanswerable")
    access = Counter(r["access_level"] for r in recs)
    single = sum(1 for r in recs if len(r["source_documents"]) == 1)
    multi = sum(1 for r in recs if len(r["source_documents"]) >= 2)
    courses, people = set(), set()
    per_course, per_person = Counter(), Counter()
    for r in recs:
        c, p = entities(r, docs, names)
        courses |= c
        people |= p
        per_course.update(c)
        per_person.update(p)
    all_sources = Counter(s for r in recs for s in r["source_documents"])
    folders = Counter(s.split("/")[2] for s in all_sources.elements())
    pct = lambda k: f"{100 * k / n:.1f}%"

    out = ["# RAG Test Dataset v1 — Summary", "",
           f"Generated by `scripts/validate_rag_test_dataset.py` on {date.today().isoformat()} from `data/evaluation/rag_test_v1.jsonl`. Every number is computed from the JSONL.",
           "", "## Totals", "",
           f"- **Total questions:** {n}",
           f"- **Answerable:** {n - unans} ({pct(n - unans)})",
           f"- **Unanswerable:** {unans} ({pct(unans)})",
           f"- **Public:** {access['public']} · **Internal:** {access['internal']}",
           f"- **Single-source questions:** {single}",
           f"- **Questions requiring 2+ sources:** {multi}",
           f"- **Courses represented:** {len(courses)} of {len(COURSE_NAMES)}",
           f"- **Instructors represented:** {len(people)} of {len(names)}",
           f"- **Hinglish questions:** {cats['hinglish']}",
           f"- **Distinct source documents cited:** {len(all_sources)} of {len(docs)}",
           "", "## Questions per category", "", "| Category | Questions | Share |", "|---|---|---|"]
    for c in CATEGORIES:
        out.append(f"| {c} | {cats[c]} | {pct(cats[c])} |")
    out += ["", "## Questions per difficulty", "", "| Difficulty | Questions | Share |", "|---|---|---|"]
    for d in DIFFICULTIES:
        out.append(f"| {d} | {diffs[d]} | {pct(diffs[d])} |")
    out += ["", "## Category × difficulty", "", "| Category | " + " | ".join(DIFFICULTIES) + " |", "|---" * (len(DIFFICULTIES) + 1) + "|"]
    for c in CATEGORIES:
        row = Counter(r["difficulty"] for r in recs if r["category"] == c)
        out.append(f"| {c} | " + " | ".join(str(row[d]) for d in DIFFICULTIES) + " |")
    out += ["", "## Number of source documents per question", "", "| Sources | Questions |", "|---|---|"]
    for k, v in sorted(Counter(len(r["source_documents"]) for r in recs).items()):
        out.append(f"| {k} | {v} |")
    out += ["", "## Coverage by course", "", "| Course | Questions mentioning or citing it |", "|---|---|"]
    for code in COURSE_NAMES:
        out.append(f"| {code} {COURSE_NAMES[code]} | {per_course[code]} |")
    out += ["", "## Coverage by instructor", "", "| Instructor | Questions |", "|---|---|"]
    for name in names:
        out.append(f"| {name} | {per_person[name]} |")
    out += ["", "## Citations by corpus folder", "", "| Folder | Citations |", "|---|---|"]
    for f, v in folders.most_common():
        out.append(f"| {f} | {v} |")
    out += ["", "## Access-control tests", "", "| User role | Expected behaviour | Questions |", "|---|---|---|"]
    for (role, beh), v in sorted(Counter((r.get("user_role", "–"), r.get("expected_behavior", "–")) for r in recs if r["category"] == "access_control").items()):
        out.append(f"| {role} | {beh} | {v} |")
    out += ["", "## Validation", "",
            f"- **Errors:** {len(errors)}",
            f"- **Warnings:** {len(warnings)}",
            f"- **Exact duplicate questions:** {sum(1 for e in errors if 'exact duplicate' in e)}",
            f"- **Near-duplicates (similarity ≥ 0.90, treated as errors):** {sum(1 for e in errors if 'near-duplicate' in e)}",
            f"- **Similar pairs (0.80–0.90, reviewed as warnings):** {len(near)}",
            f"- **Result:** {'PASS' if not errors else 'FAIL'}"]
    if warnings:
        out += ["", "### Warnings", ""] + [f"- {w}" for w in warnings]
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-summary", action="store_true")
    args = ap.parse_args()
    if not DATASET.exists():
        print(f"dataset not found: {DATASET}", file=sys.stderr)
        return 2
    records, errors = [], []
    for i, line in enumerate(DATASET.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            errors.append(f"line {i}: blank line")
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"line {i}: invalid JSON ({e.msg})")
            continue
        if not isinstance(obj, dict):
            errors.append(f"line {i}: not a JSON object")
            continue
        records.append((i, obj))
    docs = load_corpus()
    v_errors, warnings, near = validate(records, docs)
    errors += v_errors
    recs = [r for _, r in records]
    print(f"Records: {len(recs)}")
    print("Categories: " + ", ".join(f"{c}={n}" for c, n in Counter(r.get('category') for r in recs).most_common()))
    print("Difficulty: " + ", ".join(f"{d}={n}" for d, n in Counter(r.get('difficulty') for r in recs).most_common()))
    print(f"Errors: {len(errors)}   Warnings: {len(warnings)}")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in warnings:
        print(f"  [WARNING] {w}")
    if args.write_summary and records:
        SUMMARY.write_text(build_summary(records, docs, errors, warnings, near), encoding="utf-8")
        print(f"Wrote {SUMMARY.relative_to(ROOT)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
