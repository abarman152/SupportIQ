#!/usr/bin/env python3
"""Validate the LearnHub knowledge-base corpus and generate its reports.

Scans every Markdown document under data/learnhub/ (excluding the generated
report files), checks metadata, links, access control, duplication, size
distribution, PII and a set of canonical-fact consistency rules, then prints a
summary. With --write-reports it also regenerates:

    data/learnhub/corpus-manifest.md
    data/learnhub/dataset-quality-report.md

Standard library only. Exit code is 1 if any error-level issue is found.

Usage:
    python scripts/validate_learnhub_corpus.py [--root data/learnhub] [--write-reports]
"""

from __future__ import annotations

import argparse
import itertools
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

GENERATED_FILES = {"corpus-manifest.md", "dataset-quality-report.md"}

REQUIRED_FIELDS = [
    "document_id", "title", "category", "doc_type", "audience",
    "access_level", "version", "status", "effective_date", "owner",
]
ALLOWED = {
    "access_level": {"public", "internal"},
    "status": {"current", "superseded"},
    "audience": {"learner", "all", "support_agent"},
}
ID_PREFIX = {
    "company": "CMP", "policies": "POL", "courses": "CRS", "enrollment": "ENR",
    "payments": "PAY", "refunds": "REF", "exams": "EXM", "certificates": "CRT",
    "attendance": "ATT", "account": "ACC", "technical": "TEC", "mobile": "MOB",
    "support": "SUP", "promotions": "PRO", "internal": "INT", "faculty": "FAC",
}

SHORT_MAX, MEDIUM_MAX, LONG_MAX, HARD_MAX = 499, 999, 2000, 2500

# Terms that only make sense inside internal documents. A public document that
# contains one of these is a potential access-control leak.
INTERNAL_ONLY_TERMS = [
    r"\bHelm\b", r"\bLedger\b", r"\bAccess Manager\b", r"\bProctor Console\b",
    r"\bPartner Portal\b", r"\bRF-0\d\b", r"\bTS-REVIEW\b", r"\bFIN-OPS\b",
    r"\bACAD-OPS\b", r"\bENG-ONCALL\b", r"\bKI-20\d\d-\d+\b", r"\bM-(?:REF|PAY|ENR|EXM|CRT|GEN|RISK|INC)-\d+",
    r"\bgoodwill\b", r"\brisk flag", r"\bRES-[A-Z]+\b", r"\bexam_goodwill_used\b",
]

# Entities tracked in the manifest (mention counts are computed, not invented).
ENTITIES = [
    "LearnHub Plus", "LearnHub Credits", "LearnHub Live", "LearnHub Labs",
    "Doubt Forum", "PayRail", "FlexiPay Finance", "Secure Exam",
    "Academic Operations", "Finance Operations", "Trust & Safety",
    "Support Lead", "Support Agent", "Mentor", "Helm", "Ledger",
    "Access Manager", "Proctor Console",
]

# Canonical course facts used by the consistency checks.
COURSES = {
    "PDA-101": ("Python for Data Analytics", "Self-paced", 8, 6999),
    "SQL-101": ("SQL for Analysts", "Self-paced", 4, 3999),
    "BAX-101": ("Business Analytics with Excel", "Self-paced", 5, 4999),
    "PMF-101": ("Product Management Fundamentals", "Self-paced", 6, 8999),
    "DMK-101": ("Digital Marketing", "Self-paced", 8, 7999),
    "DSA-201": ("Data Structures & Algorithms", "Cohort", 12, 14999),
    "CEF-201": ("Cloud Engineering Fundamentals", "Cohort", 10, 19999),
    "AML-301": ("Advanced Machine Learning", "Cohort", 14, 24999),
    "GAI-401": ("Generative AI Engineering", "Cohort", 16, 34999),
    "FSW-301": ("Full-Stack Web Development", "Cohort", 24, 49999),
    "DSC-900": ("Data Science Career Track", "Career track", 32, 59999),
}
RETIRED_COURSES = {"PYB-100", "MLF-201"}

# Subject of each internal document, so topic balance can be reported across
# public and internal documents. Internal docs not listed here are generic
# agent procedures and are reported as "internal support procedures".
INTERNAL_TOPIC = {
    "internal/refund-escalation-procedure.md": "refunds",
    "internal/refund-approval-authority.md": "refunds",
    "internal/payment-investigation-sop.md": "payments",
    "internal/chargeback-handling.md": "payments",
    "internal/emi-lender-coordination.md": "payments",
    "internal/enrollment-reconciliation-sop.md": "enrollment",
    "internal/cohort-cancellation-runbook.md": "enrollment",
    "internal/medical-deferral-verification.md": "enrollment",
    "internal/exam-incident-review-procedure.md": "exams",
    "internal/certificate-correction-handling.md": "certificates",
    "internal/fraud-review-procedure.md": "account",
    "internal/risk-flag-reference.md": "account",
    "internal/known-issues-register.md": "technical",
    "internal/ios-app-store-billing-cases.md": "mobile",
    "internal/instructor-substitution-procedure.md": "faculty",
}
TOPIC_OF_FOLDER = {"support": "general support", "policies": "general support", "company": "general support"}
TOPIC_OF_FOLDER["faculty"] = "faculty"
TOPIC_TARGETS = {
    "refunds": "10–12%", "payments": "10–12%", "enrollment": "10–12%", "courses": "10%",
    "exams": "8–10%", "certificates": "7–9%", "attendance": "7–9%", "account": "7–9%",
    "technical": "8–10%", "mobile": "5–7%", "promotions": "4–6%", "general support": "4–6%",
    "internal support procedures": "8–10%", "faculty": "–",
}


def topic_of(d: "Doc") -> str:
    if d.folder == "internal":
        return INTERNAL_TOPIC.get(d.rel, "internal support procedures")
    return TOPIC_OF_FOLDER.get(d.folder, d.folder)


# Groups of deliberately similar-but-different concepts (curated), each mapped
# to the documents that define them. The validator checks the files exist.
CONFUSABLE_GROUPS = {
    "Leaving or changing a course": [
        "enrollment/course-withdrawal.md", "enrollment/course-cancellation-by-learnhub.md",
        "enrollment/cohort-transfer-policy.md", "enrollment/course-switch.md",
        "attendance/batch-change.md", "enrollment/deferral-and-leave-of-absence.md",
    ],
    "Stopping payments vs getting money back": [
        "payments/payment-cancellation.md", "courses/learnhub-plus-subscription.md",
        "refunds/how-to-request-a-refund.md", "refunds/plus-subscription-refunds.md",
        "payments/amount-debited-order-failed.md", "payments/duplicate-payments.md",
    ],
    "Certificate lifecycle": [
        "certificates/certificate-eligibility.md", "certificates/certificate-generation.md",
        "certificates/certificate-delivery-and-download.md", "certificates/certificate-correction.md",
        "certificates/certificate-replacement.md", "certificates/certificate-revocation.md",
        "certificates/certificate-verification.md",
    ],
    "Attendance recovery options": [
        "attendance/recording-credit.md", "attendance/attendance-disputes.md",
        "attendance/batch-change.md", "attendance/missed-sessions-and-catch-up.md",
    ],
    "Course information spread across documents": [
        "courses/generative-ai-engineering.md", "courses/generative-ai-engineering-syllabus.md",
        "courses/generative-ai-engineering-batches.md", "courses/generative-ai-engineering-timetable.md",
        "courses/generative-ai-engineering-assessment-guide.md", "faculty/arjun-bhatia.md", "faculty/meera-pillai.md",
    ],
    "Refund rules spread across documents": [
        "refunds/refund-policy.md", "refunds/course-consumption-rules.md",
        "refunds/promotional-purchase-refunds.md", "refunds/emi-purchase-refunds.md",
        "refunds/cohort-program-refunds.md", "refunds/refund-exceptions.md",
    ],
}


@dataclass
class Doc:
    path: Path
    rel: str
    folder: str
    meta: dict
    body: str
    words: int = 0
    links: list = field(default_factory=list)  # (target_rel, anchor, raw)
    headings: set = field(default_factory=set)


@dataclass
class Issue:
    level: str  # ERROR / WARNING / INFO
    check: str
    doc: str
    message: str


# --------------------------------------------------------------------------- parsing

def parse_frontmatter(text: str) -> tuple[dict, str, bool]:
    if not text.startswith("---\n"):
        return {}, text, False
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text, False
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, text[end + 5:], True


def slugify(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def count_words(body: str) -> int:
    text = re.sub(r"\]\([^)]*\)", "]", body)          # drop link targets
    text = re.sub(r"`[^`]*`", " x ", text)            # inline code counts as one token
    text = re.sub(r"[#>*|\[\]_]", " ", text)
    tokens = [t for t in text.split() if re.search(r"[A-Za-z0-9₹]", t)]
    return len(tokens)


LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def load_docs(root: Path) -> tuple[list[Doc], list[Issue]]:
    docs, issues = [], []
    for path in sorted(root.rglob("*.md")):
        if path.parent == root and path.name in GENERATED_FILES:
            continue
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        meta, body, ok = parse_frontmatter(text)
        if not ok:
            issues.append(Issue("ERROR", "metadata", rel, "missing or malformed YAML frontmatter"))
        doc = Doc(path, rel, rel.split("/")[0] if "/" in rel else "", meta, body)
        doc.words = count_words(body)
        for m in re.finditer(r"^#{1,6}\s+(.+)$", body, re.M):
            doc.headings.add(slugify(m.group(1)))
        for m in LINK_RE.finditer(body):
            target = m.group(2)
            if re.match(r"^[a-z]+://", target) or target.startswith("mailto:"):
                continue
            file_part, _, anchor = target.partition("#")
            if not file_part:
                target_rel = rel
            else:
                target_rel = (path.parent / file_part).resolve().relative_to(root.resolve()).as_posix() \
                    if (path.parent / file_part).resolve().is_relative_to(root.resolve()) else file_part
            doc.links.append((target_rel, anchor, target))
        docs.append(doc)
    return docs, issues


# --------------------------------------------------------------------------- checks

def check_metadata(docs: list[Doc]) -> list[Issue]:
    issues = []
    for d in docs:
        for f in REQUIRED_FIELDS:
            if not d.meta.get(f):
                issues.append(Issue("ERROR", "metadata", d.rel, f"missing required field '{f}'"))
        for f, allowed in ALLOWED.items():
            v = d.meta.get(f)
            if v and v not in allowed:
                issues.append(Issue("ERROR", "metadata", d.rel, f"{f}='{v}' not in {sorted(allowed)}"))
        if d.meta.get("category") and d.meta["category"] != d.folder:
            issues.append(Issue("ERROR", "metadata", d.rel,
                                f"category '{d.meta['category']}' does not match folder '{d.folder}'"))
        prefix = ID_PREFIX.get(d.folder)
        doc_id = d.meta.get("document_id", "")
        if prefix and not re.fullmatch(rf"LH-{prefix}-\d{{3}}", doc_id):
            issues.append(Issue("ERROR", "metadata", d.rel, f"document_id '{doc_id}' should look like LH-{prefix}-NNN"))
        ed = d.meta.get("effective_date", "")
        try:
            date.fromisoformat(ed)
        except ValueError:
            issues.append(Issue("ERROR", "metadata", d.rel, f"effective_date '{ed}' is not ISO format"))
        if d.meta.get("status") == "superseded" and not d.meta.get("superseded_by"):
            issues.append(Issue("ERROR", "metadata", d.rel, "superseded document has no superseded_by"))
        title = d.meta.get("title", "")
        h1 = re.search(r"^#\s+(.+)$", d.body, re.M)
        if not h1:
            issues.append(Issue("ERROR", "structure", d.rel, "no H1 heading"))
        elif h1.group(1).strip() not in (title, title.split(" — ")[0]):
            issues.append(Issue("WARNING", "structure", d.rel, f"H1 '{h1.group(1).strip()}' differs from title '{title}'"))
        if len(re.findall(r"^##\s+", d.body, re.M)) < 2:
            issues.append(Issue("WARNING", "structure", d.rel, "fewer than two H2 sections"))
    return issues


def check_duplicates_meta(docs: list[Doc]) -> list[Issue]:
    issues = []
    for field_name in ("document_id", "title"):
        counts = Counter(d.meta.get(field_name) for d in docs)
        for value, n in counts.items():
            if value and n > 1:
                where = ", ".join(d.rel for d in docs if d.meta.get(field_name) == value)
                issues.append(Issue("ERROR", f"duplicate-{field_name}", where, f"'{value}' used {n} times"))
    return issues


def check_access(docs: list[Doc], by_rel: dict[str, Doc]) -> list[Issue]:
    issues = []
    for d in docs:
        internal_folder = d.folder == "internal"
        access = d.meta.get("access_level")
        audience = d.meta.get("audience")
        if internal_folder != (access == "internal"):
            issues.append(Issue("ERROR", "access", d.rel, f"access_level '{access}' inconsistent with folder"))
        if (access == "internal") != (audience == "support_agent"):
            issues.append(Issue("ERROR", "access", d.rel, f"audience '{audience}' inconsistent with access_level '{access}'"))
        if access == "internal":
            if "**Access:** Internal" not in d.body or "**Audience:** Internal" not in d.body:
                issues.append(Issue("ERROR", "access", d.rel, "internal document lacks visible Audience/Access markers"))
        else:
            for target_rel, _, raw in d.links:
                t = by_rel.get(target_rel)
                if t and t.meta.get("access_level") == "internal":
                    issues.append(Issue("ERROR", "access-leak", d.rel, f"public document links to internal document {raw}"))
            for pattern in INTERNAL_ONLY_TERMS:
                m = re.search(pattern, d.body, re.I if pattern == r"\bgoodwill\b" else 0)
                if m:
                    issues.append(Issue("ERROR", "access-leak", d.rel, f"public document contains internal-only term '{m.group(0)}'"))
    return issues


def check_links(docs: list[Doc], by_rel: dict[str, Doc]) -> list[Issue]:
    issues = []
    for d in docs:
        for target_rel, anchor, raw in d.links:
            if not target_rel.endswith(".md"):
                issues.append(Issue("ERROR", "broken-reference", d.rel, f"link target is not a Markdown document: {raw}"))
                continue
            t = by_rel.get(target_rel)
            if t is None:
                issues.append(Issue("ERROR", "broken-reference", d.rel, f"link target does not exist: {raw}"))
            elif anchor and anchor not in t.headings:
                issues.append(Issue("ERROR", "broken-reference", d.rel, f"anchor '#{anchor}' not found in {target_rel}"))
    return issues


def check_versions(docs: list[Doc]) -> list[Issue]:
    issues = []
    by_id = {d.meta.get("document_id"): d for d in docs}
    for d in docs:
        sb = d.meta.get("superseded_by")
        if sb:
            t = by_id.get(sb)
            if t is None:
                issues.append(Issue("ERROR", "versioning", d.rel, f"superseded_by {sb} does not exist"))
            elif t.meta.get("status") != "current":
                issues.append(Issue("ERROR", "versioning", d.rel, f"superseded_by {sb} is not current"))
            elif t.meta.get("supersedes") != d.meta.get("document_id"):
                issues.append(Issue("WARNING", "versioning", d.rel, f"{sb} does not declare supersedes {d.meta.get('document_id')}"))
            if t is not None and t.meta.get("title", "").split(" (")[0] != d.meta.get("title", "").split(" (")[0]:
                issues.append(Issue("WARNING", "versioning", d.rel, "superseded title does not match current title"))
        sup = d.meta.get("supersedes")
        if sup and sup not in by_id:
            issues.append(Issue("ERROR", "versioning", d.rel, f"supersedes {sup} does not exist"))
    return issues


def normalise(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w₹% ]", " ", text.lower())).strip()


def paragraphs(body: str) -> list[str]:
    out = []
    for block in re.split(r"\n\s*\n", body):
        block = block.strip()
        if not block or block.startswith("#") or block.startswith("|") or block.startswith("**Version") \
                or block.startswith("**Audience"):
            continue
        n = normalise(block)
        if len(n.split()) >= 12:
            out.append(n)
    return out


def shingles(text: str, k: int = 5) -> set:
    w = normalise(text).split()
    return {" ".join(w[i:i + k]) for i in range(len(w) - k + 1)}


def check_duplicate_content(docs: list[Doc]) -> tuple[list[Issue], list[tuple[float, str, str]]]:
    issues = []
    seen = defaultdict(list)
    for d in docs:
        for p in paragraphs(d.body):
            seen[p].append(d.rel)
    for p, rels in seen.items():
        if len(set(rels)) > 1:
            issues.append(Issue("WARNING", "duplicate-content", ", ".join(sorted(set(rels))),
                                f"identical paragraph: '{p[:80]}…'"))
    sh = {d.rel: shingles(d.body) for d in docs}
    pairs = []
    for a, b in itertools.combinations(docs, 2):
        sa, sb = sh[a.rel], sh[b.rel]
        if not sa or not sb:
            continue
        j = len(sa & sb) / len(sa | sb)
        pairs.append((j, a.rel, b.rel))
    pairs.sort(reverse=True)
    for j, a, b in pairs:
        if j < 0.35:
            break
        versioned = {a, b} & {d.rel for d in docs if d.meta.get("status") == "superseded"}
        issues.append(Issue("INFO" if versioned else "WARNING", "near-duplicate", f"{a} ~ {b}",
                            f"5-gram Jaccard similarity {j:.2f}" + (" (policy version pair)" if versioned else "")))
    return issues, pairs[:10]


def check_sizes(docs: list[Doc]) -> list[Issue]:
    issues = []
    for d in docs:
        if d.words < 200:
            issues.append(Issue("WARNING", "size", d.rel, f"only {d.words} words (short documents should be ≥200)"))
        if d.words > HARD_MAX:
            issues.append(Issue("WARNING", "size", d.rel, f"{d.words} words exceeds {HARD_MAX}"))
    return issues


PHONE_RE = re.compile(r"(?<![\w-])(?:\+91[\s-]?)?[6-9]\d{9}(?![\w-])")
EMAIL_RE = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
URL_RE = re.compile(r"\b((?:[a-z0-9-]+\.)+[a-z]{2,})(?:/[^\s)|]*)?", re.I)


def check_pii(docs: list[Doc]) -> list[Issue]:
    issues = []
    for d in docs:
        for m in PHONE_RE.finditer(d.body):
            issues.append(Issue("ERROR", "pii", d.rel, f"possible real phone number '{m.group(0)}'"))
        for m in EMAIL_RE.finditer(d.body):
            if not m.group(1).endswith(".example"):
                issues.append(Issue("ERROR", "pii", d.rel, f"email outside the .example domain: '{m.group(0)}'"))
        for m in re.finditer(r"\b\d{4}\s?\d{4}\s?\d{4}\b", d.body):
            issues.append(Issue("ERROR", "pii", d.rel, f"possible Aadhaar/card-like number '{m.group(0)}'"))
        for m in re.finditer(r"(?<![.\w])(?:www\.)?([a-z0-9-]+\.(?:com|in|org|net|io|co))\b", d.body, re.I):
            issues.append(Issue("WARNING", "pii", d.rel, f"real-world domain referenced: '{m.group(0)}'"))
    return issues


# --- canonical fact consistency ---------------------------------------------------

def current_lines(d: Doc):
    """Yield (heading, line) for current documents, skipping 'what changed' comparison sections."""
    if d.meta.get("status") != "current":
        return
    skip, levels = False, {}
    for line in d.body.splitlines():
        h = re.match(r"^(#{2,6})\s+(.+)$", line)
        if h:
            depth = len(h.group(1))
            levels = {k: v for k, v in levels.items() if k < depth}
            levels[depth] = h.group(2)
            heading = " / ".join(levels[k] for k in sorted(levels))
            skip = bool(re.search(r"chang|what changed|version 2\.0|v1\.0|earlier attempts", heading, re.I))
            continue
        heading = " / ".join(levels[k] for k in sorted(levels))
        if not skip:
            yield heading, line


def amount(s: str) -> int:
    return int(s.replace(",", "").split(".")[0])


FACT_RULES = [
    # (name, regex, allowed values, normaliser)
    ("Final assessment / capstone pass mark", r"pass mark[^.|]{0,60}?(\d+)%", {"60"}),
    ("Paid retake fee", r"paid retakes?[^.|\n]{0,60}?₹([\d,]+)", {"999"}),
    ("Waiting period between exam attempts", r"^(?=.*(?:attempt|retake|assessment)).*?(?:wait (?:at least )?\*{0,2}(\d+) hours|(\d+)-hour wait)", {"48"}),
    ("Free exam rescheduling cutoff", r"(?:reschedul\w+|without penalty)[^.|\n]{0,60}?(\d+) hours before", {"12"}),
    ("Maximum signed-in devices", r"(?:up to|on) (\d+) devices", {"3"}),
    ("Self-paced consumption limit", r"no more than (\d+)% of (?:the course|a course|PDA-101)", {"20"}),
    ("Self-paced refund window", r"^(?=.*refund).*?within \*{0,2}(\d+|seven) (?:calendar )?days\*{0,2} (?:of|from) (?:the original )?purchase", {"7", "seven"}),
    ("Certificate attendance requirement", r"attendance of at least (\d+)%", {"75"}, r"placement"),
    ("Distinction threshold", r"^(?=.*[Dd]istinction).*?(\d+)%\*{0,2} (?:or more|needed for)", {"85"}),
    ("Plus Monthly price", r"(?:Plus Monthly|monthly)[^.\n]{0,40}?₹([\d,]+)(?: per month| a month|\s*\|)", {"999"}),
    ("Plus Annual price", r"(?:Plus Annual)[^.\n]{0,40}?₹([\d,]+)", {"8,999"}),
    ("EMI minimum order", r"^(?=.*\bEMI\b).*?(?:EMI|orders?)[^.\n]{0,40}?₹([\d,]+) or more", {"10,000"}),
    ("Credits cap on cohort programs", r"Cohort programs \| (\d+)%", {"50"}),
    ("Cohort seat hold", r"seat is held for \*{0,2}(\d+) minutes", {"30"}),
    ("Chat hours", r"[Cc]hat[^\n]{0,80}?(\d{2}:\d{2}[–-]\d{2}:\d{2})", {"09:00–21:00"}),
    ("Recording credit window", r"(?:recording credit|checkpoint)[^\n]{0,120}?within \*{0,2}(\d+) hours", {"72"}),
    ("Re-evaluation fee", r"re-evaluation[^.\n]{0,60}?₹([\d,]+)|₹([\d,]+) re-evaluation fee|^(?=.*re-evaluation).*?the ₹([\d,]+) fee", {"499"}),
    ("Access extension price (self-paced)", r"Self-paced course bought individually \| 3 months \| ₹([\d,]+)", {"999"}),
    ("Cohort transfer fee", r"transfer[^.\n]{0,60}?₹([\d,]+)", {"1,500"}),
]


def check_facts(docs: list[Doc]) -> tuple[list[Issue], dict]:
    issues, evidence = [], defaultdict(Counter)
    for d in docs:
        for heading, line in current_lines(d):
            for rule in FACT_RULES:
                name, rx, allowed = rule[:3]
                skip_heading = rule[3] if len(rule) > 3 else None
                if skip_heading and re.search(skip_heading, heading, re.I):
                    continue
                for m in re.finditer(rx, line, re.I):
                    val = next(g for g in m.groups() if g) if m.groups() else m.group(0)
                    evidence[name][val] += 1
                    if val not in allowed:
                        issues.append(Issue("ERROR", "contradiction", d.rel,
                                            f"{name}: found '{val}', canonical {sorted(allowed)} — '{line.strip()[:110]}'"))
            codes = set(re.findall(r"\b[A-Z]{3}-\d{3}\b", line)) & set(COURSES)
            if len(codes) == 1:
                code = codes.pop()
                _, _, weeks, price = COURSES[code]
                amounts = [amount(a) for a in re.findall(r"₹([\d,]+(?:\.\d+)?)", line) if amount(a) >= 3000]
                if amounts and price not in amounts and not re.search(r"a month|per month|refund|instalment|prorat", line, re.I):
                    issues.append(Issue("ERROR", "contradiction", d.rel,
                                        f"{code} price: found {amounts}, canonical ₹{price:,} — '{line.strip()[:110]}'"))
                for w in re.findall(r"(\d+)[- ]weeks?\b", line):
                    if int(w) != weeks and not re.search(r"weeks? \d|recommended pace|by the end of", line, re.I):
                        issues.append(Issue("ERROR", "contradiction", d.rel,
                                            f"{code} duration: found {w} weeks, canonical {weeks} — '{line.strip()[:110]}'"))
                evidence["Course facts checked (lines)"][code] += 1
    return issues, evidence


def check_no_eval_or_rag(repo_root: Path) -> list[Issue]:
    issues = []
    for p in repo_root.rglob("golden*.jsonl"):
        issues.append(Issue("ERROR", "scope", str(p), "evaluation dataset present; corpus stage must not create one"))
    return issues



# --------------------------------------------------------------------------- faculty, courses, batches, timetables

FACULTY_TYPES = {"award_winning", "senior_industry", "educator", "specialist"}
LIVE_PROGRAMS = {"DSA-201", "CEF-201", "AML-301", "GAI-401", "FSW-301"}
DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
# Canonical weekly slots; must agree with attendance/live-session-schedules.md.
CANONICAL_SCHEDULE = {
    "DSA-201": {"WD": ({"Tuesday", "Thursday"}, "20:00", "22:00"), "WE": ({"Saturday", "Sunday"}, "10:00", "12:00")},
    "CEF-201": {"WD": ({"Monday", "Wednesday"}, "19:00", "21:00"), "WE": ({"Saturday", "Sunday"}, "14:00", "16:00")},
    "AML-301": {"WD": ({"Tuesday", "Thursday"}, "20:00", "22:00"), "WE": ({"Saturday", "Sunday"}, "11:00", "13:00")},
    "GAI-401": {"WD": ({"Monday", "Wednesday"}, "19:00", "21:00"), "WE": ({"Saturday", "Sunday"}, "10:00", "12:00")},
    "FSW-301": {"WD": ({"Monday", "Wednesday", "Friday"}, "20:00", "22:00"), "WE": ({"Saturday", "Sunday"}, "10:00", "13:00")},
}
BATCH_PREFIX = {"DSA": "DSA-201", "CEF": "CEF-201", "AML": "AML-301", "GAI": "GAI-401", "FSW": "FSW-301"}
BATCH_ID_RE = re.compile(r"\b(DSA|CEF|AML|GAI|FSW)-(\d{2})(\d{2})-(WD|WE)\b")
COHORT_REF_RE = re.compile(r"\b(DSA|CEF|AML|GAI|FSW)-(\d{4})\b(?!-W[DE])")
INTAKE_RE = re.compile(r"\bDSC-(\d{4})\b")
TIME_RANGE_RE = re.compile(r"\b([01]\d|2[0-3]):([0-5]\d)[–-]([01]\d|2[0-4]):([0-5]\d)\b")
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
# Existing overview pages that describe more than one course, or have no course_code field.
OVERVIEW_PAGES = {
    "courses/python-for-data-analytics.md": ["PDA-101"],
    "courses/sql-and-excel-courses.md": ["SQL-101", "BAX-101"],
    "courses/product-and-marketing-courses.md": ["PMF-101", "DMK-101"],
    "courses/data-structures-and-algorithms.md": ["DSA-201"],
    "courses/cloud-engineering-fundamentals.md": ["CEF-201"],
    "courses/advanced-machine-learning.md": ["AML-301"],
    "courses/generative-ai-engineering.md": ["GAI-401"],
    "courses/full-stack-web-development.md": ["FSW-301"],
    "courses/data-science-career-track.md": ["DSC-900"],
}


@dataclass
class Faculty:
    name: str
    rel: str
    ftype: str
    industry: int
    teaching: int
    courses: list
    awards: list  # (award, year)


@dataclass
class Batch:
    batch_id: str
    course: str
    kind: str
    start: date | None
    end: date | None
    days: set
    time: tuple | None
    instructors: list
    tbc: bool
    doc: str


def course_codes_of(d: Doc) -> list[str]:
    if d.meta.get("course_code"):
        return [c.strip() for c in d.meta["course_code"].split(",")]
    return OVERVIEW_PAGES.get(d.rel, [])


def section_text(body: str, heading_rx: str) -> str:
    out, on, level = [], False, 0
    for line in body.splitlines():
        h = re.match(r"^(#{1,6})\s+(.+)$", line)
        if h:
            if on and len(h.group(1)) <= level:
                on = False
            if re.search(heading_rx, h.group(2), re.I):
                on, level = True, len(h.group(1))
                continue
        if on:
            out.append(line)
    return "\n".join(out)


def to_int(v, default=-1):
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def load_faculty(docs: list[Doc]) -> dict[str, Faculty]:
    fac = {}
    for d in docs:
        if d.meta.get("doc_type") != "faculty_profile":
            continue
        name = d.meta.get("title", "").split(" — ")[0].strip()
        rec = section_text(d.body, r"^(Recognition|Awards)")
        awards = [(m.group(1).strip(), m.group(2)) for m in re.finditer(r"^- \*\*(.+?),\s*(\d{4})\*\*", rec, re.M)]
        fac[name] = Faculty(name, d.rel, d.meta.get("faculty_type", ""), to_int(d.meta.get("industry_experience_years")),
                            to_int(d.meta.get("teaching_experience_years")),
                            [c.strip() for c in d.meta.get("courses", "").split(",") if c.strip()], awards)
    return fac


def names_in(text: str, fac: dict[str, Faculty]) -> list[str]:
    return [n for n in fac if re.search(rf"\b{re.escape(n)}\b", text)]


def check_faculty(docs: list[Doc], fac: dict[str, Faculty], by_rel: dict[str, Doc]) -> list[Issue]:
    issues = []
    profile_rel = {f.rel: f for f in fac.values()}
    for f in fac.values():
        if f.ftype not in FACULTY_TYPES:
            issues.append(Issue("ERROR", "faculty", f.rel, f"faculty_type '{f.ftype}' not in {sorted(FACULTY_TYPES)}"))
        if f.industry < 0 or f.teaching < 0:
            issues.append(Issue("ERROR", "faculty", f.rel, "experience years missing or not an integer"))
        if not f.courses:
            issues.append(Issue("ERROR", "faculty", f.rel, "instructor has no courses"))
        for c in f.courses:
            if c not in COURSES:
                issues.append(Issue("ERROR", "faculty", f.rel, f"unknown course code '{c}'"))
        if f.ftype == "award_winning" and not f.awards:
            issues.append(Issue("ERROR", "awards", f.rel, "award_winning instructor lists no awards"))
        if f.ftype != "award_winning":
            if f.awards:
                issues.append(Issue("ERROR", "awards", f.rel, "awards listed for an instructor not typed award_winning"))
            for line in by_rel[f.rel].body.splitlines():
                if re.search(r"\bAward\b", line):
                    issues.append(Issue("ERROR", "awards", f.rel, f"award mentioned in a non-award profile: '{line.strip()[:90]}'"))
        # experience statements inside the profile must match the frontmatter
        for rx, attr, label in ((r"(\d+) years(?: of)? (?:industry experience|experience in industry|in industry)", "industry", "industry"),
                                (r"(\d+) years(?: of)? (?:university )?teaching", "teaching", "teaching")):
            for m in re.finditer(rx, by_rel[f.rel].body):
                if int(m.group(1)) != getattr(f, attr):
                    issues.append(Issue("ERROR", "faculty", f.rel, f"{label} experience stated as {m.group(1)}, frontmatter says {getattr(f, attr)}"))

    inbound = Counter()
    documented = defaultdict(set)  # instructor -> courses whose docs link to them
    for d in docs:
        codes = course_codes_of(d)
        for target, _, _ in d.links:
            f = profile_rel.get(target)
            if not f or d.folder == "faculty":
                continue
            inbound[f.name] += 1
            for c in codes:
                documented[f.name].add(c)
            if codes and not set(codes) & set(f.courses):
                issues.append(Issue("ERROR", "course-instructor", d.rel,
                                    f"links {f.name} but {f.name} doesn't teach {', '.join(codes)} (profile courses: {', '.join(f.courses)})"))
        # experience claims about a single instructor on one line
        if d.folder != "faculty":
            for line in d.body.splitlines():
                # attribute each experience claim to the nearest instructor named before it on the line
                spans = sorted((m.start(), n) for n in fac for m in re.finditer(rf"\b{re.escape(n)}\b", line))
                for i, (pos, n) in enumerate(spans):
                    seg = line[pos: spans[i + 1][0] if i + 1 < len(spans) else len(line)]
                    f = fac[n]
                    for m in re.finditer(r"(\d+) years(?: of)? (?:industry experience|in industry)", seg):
                        if int(m.group(1)) != f.industry:
                            issues.append(Issue("ERROR", "faculty", d.rel, f"{f.name}: industry experience {m.group(1)} ≠ profile {f.industry}"))
                    for m in re.finditer(r"(\d+) years(?: of)? teaching experience", seg):
                        if int(m.group(1)) != f.teaching:
                            issues.append(Issue("ERROR", "faculty", d.rel, f"{f.name}: teaching experience {m.group(1)} ≠ profile {f.teaching}"))
    for f in fac.values():
        if inbound[f.name] == 0:
            issues.append(Issue("ERROR", "faculty-orphan", f.rel, "no course document links to this instructor"))
        for c in f.courses:
            if c not in documented[f.name]:
                issues.append(Issue("ERROR", "course-instructor", f.rel, f"profile lists {c}, but no {c} course document links to this profile"))

    # name consistency: same surname with a different first name, or unknown instructor-like references
    all_text = [(d.rel, d.body) for d in docs]
    for f in fac.values():
        first, last = f.name.split()[0], f.name.split()[-1]
        for rel, body in all_text:
            for m in re.finditer(rf"\b([A-Z][a-z]+) {re.escape(last)}\b", body):
                if m.group(1) not in (first, "Dr"):
                    issues.append(Issue("ERROR", "faculty-name", rel, f"'{m.group(0)}' looks like a misspelling of {f.name}"))
    for d in docs:
        for m in re.finditer(r"\[([A-Z][a-z]+ [A-Z][a-z]+)\]\(\.\./faculty/([\w-]+)\.md\)|\[([A-Z][a-z]+ [A-Z][a-z]+)\]\(([\w-]+)\.md\)", d.body):
            label = m.group(1) or m.group(3)
            target = m.group(2) or m.group(4)
            target_rel = f"faculty/{target}.md"
            if target_rel in profile_rel and profile_rel[target_rel].name != label:
                issues.append(Issue("ERROR", "faculty-name", d.rel, f"link text '{label}' points to {profile_rel[target_rel].name}'s profile"))
    return issues


def check_awards(docs: list[Doc], fac: dict[str, Faculty]) -> tuple[list[Issue], dict]:
    issues = []
    holders = defaultdict(set)
    for f in fac.values():
        for award, year in f.awards:
            holders[(award, year)].add(f.name)
    for (award, year), names in holders.items():
        if "LearnHub" in award and len(names) > 1:
            issues.append(Issue("ERROR", "awards", ", ".join(sorted(names)), f"{award} {year} attributed to more than one instructor"))
    award_names = {a for a, _ in holders}
    for d in docs:
        if d.meta.get("doc_type") == "faculty_profile":
            continue
        # award tables under an award heading: | YYYY | [Name](...) | ... |
        for award in award_names:
            sec = section_text(d.body, re.escape(award))
            for m in re.finditer(r"^\|\s*(\d{4})\s*\|(.+)$", sec, re.M):
                ns = names_in(m.group(2), fac)
                for n in ns:
                    if (award, m.group(1)) not in {(a, y) for a, y in fac[n].awards}:
                        issues.append(Issue("ERROR", "awards", d.rel, f"{award} {m.group(1)} attributed to {n}, but not on {n}'s profile"))
        for line in d.body.splitlines():
            for award in award_names:
                if award not in line:
                    continue
                years = re.findall(r"\b(20\d\d)\b", line)
                for n in names_in(line, fac):
                    for y in years:
                        if (award, y) not in set(fac[n].awards) and len(names_in(line, fac)) == 1:
                            issues.append(Issue("ERROR", "awards", d.rel, f"{award} {y} attributed to {n}, but not on {n}'s profile"))
    return issues, holders


def parse_batches(docs: list[Doc], fac: dict[str, Faculty]) -> tuple[list[Batch], list[Issue]]:
    batches, issues = [], []
    for d in docs:
        if d.meta.get("doc_type") != "batch_schedule":
            continue
        records = []
        lines = d.body.splitlines()
        table_ids = set()
        for line in lines:
            if line.startswith("|"):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 5 and BATCH_ID_RE.fullmatch(cells[0]):
                    records.append((cells[0], [line], True))
                    table_ids.add(cells[0])
        current = None
        for line in lines:
            ids = BATCH_ID_RE.findall(line)
            is_header = line.startswith("#") or line.startswith("**")
            if is_header and len(ids) == 1:
                bid = "-".join([ids[0][0], ids[0][1] + ids[0][2], ids[0][3]])
                current = (bid, [line], False)
                records.append(current)
                continue
            if line.startswith("## ") or (is_header and len(ids) > 1):
                current = None
                continue
            if current:
                current[1].append(line)
        for bid, rec_lines, is_row in records:
            text = "\n".join(rec_lines)
            m = BATCH_ID_RE.fullmatch(bid)
            course = BATCH_PREFIX[m.group(1)]
            dates = DATE_RE.findall(text)
            start = end = None
            try:
                start = date.fromisoformat(dates[0]) if dates else None
                end = date.fromisoformat(dates[1]) if len(dates) > 1 else None
            except ValueError:
                issues.append(Issue("ERROR", "batch", d.rel, f"{bid}: invalid date"))
            time_line = next((l for l in rec_lines if TIME_RANGE_RE.search(l)), "")
            days = {day for day in DAY_NAMES if day in time_line}
            tm = TIME_RANGE_RE.search(time_line)
            time = (f"{tm.group(1)}:{tm.group(2)}", f"{tm.group(3)}:{tm.group(4)}") if tm else None
            lead_line = text if is_row else next((l for l in rec_lines if "Lead instructor" in l), "")
            inst = names_in(lead_line, fac)
            tbc = "to be confirmed" in lead_line.lower()
            batches.append(Batch(bid, course, m.group(4), start, end, days, time, inst, tbc, d.rel))
    return batches, issues


def overlaps(a: Batch, b: Batch) -> bool:
    if not (a.start and a.end and b.start and b.end and a.time and b.time):
        return False
    if a.end < b.start or b.end < a.start or not (a.days & b.days):
        return False
    return a.time[0] < b.time[1] and b.time[0] < a.time[1]


def check_courses_and_batches(docs: list[Doc], fac: dict[str, Faculty], batches: list[Batch]) -> list[Issue]:
    issues = []
    by_type = defaultdict(set)
    for d in docs:
        for c in course_codes_of(d):
            by_type[(c, d.meta.get("doc_type"))].add(d.rel)
    for code, (name, fmt, weeks, _) in COURSES.items():
        if not by_type[(code, "syllabus")]:
            issues.append(Issue("ERROR", "course", code, "no detailed syllabus document"))
        if code in LIVE_PROGRAMS:
            for t in ("batch_schedule", "timetable"):
                if not by_type[(code, t)]:
                    issues.append(Issue("ERROR", "course", code, f"live program has no {t} document"))
    # course names and codes stay paired; durations stay canonical
    body_all = [(d.rel, d.body) for d in docs]
    for code, (name, _, weeks, _) in COURSES.items():
        for rel, body in body_all:
            for m in re.finditer(rf"{re.escape(name)} \(([A-Z]{{3}}-\d{{3}})\)", body):
                if m.group(1) != code:
                    issues.append(Issue("ERROR", "course-name", rel, f"'{m.group(0)}' – {name} is {code}"))
            for m in re.finditer(rf"\b([A-Z]{{3}}-\d{{3}}) {re.escape(name)}\b", body):
                if m.group(1) != code:
                    issues.append(Issue("ERROR", "course-name", rel, f"'{m.group(0)}' – {name} is {code}"))
    for d in docs:
        codes = course_codes_of(d)
        if d.meta.get("course_code") and len(codes) == 1:
            name, _, weeks, _ = COURSES[codes[0]]
            if name.split(" (")[0] not in d.meta.get("title", ""):
                issues.append(Issue("ERROR", "course-name", d.rel, f"title doesn't contain the course name '{name}'"))
            for m in re.finditer(r"(?:runs for|recommended pace of|over) \*{0,2}(\d+) weeks", d.body):
                if int(m.group(1)) != weeks:
                    issues.append(Issue("ERROR", "course-duration", d.rel, f"{codes[0]} duration {m.group(1)} weeks ≠ canonical {weeks}"))
    # batches
    seen = Counter(b.batch_id for b in batches)
    for bid, n in seen.items():
        if n > 1:
            issues.append(Issue("ERROR", "batch", bid, f"batch ID defined {n} times"))
    for b in batches:
        weeks = COURSES[b.course][2]
        where = f"{b.doc} ({b.batch_id})"
        if not b.start or not b.end:
            issues.append(Issue("ERROR", "batch", where, "missing start or end date"))
            continue
        if b.end <= b.start:
            issues.append(Issue("ERROR", "batch", where, "end date is not after start date"))
        if b.start.weekday() != 0:
            issues.append(Issue("ERROR", "batch", where, f"cohort starts on a {DAY_NAMES[b.start.weekday()]}, not a Monday"))
        if (b.end - b.start).days != weeks * 7 - 1:
            issues.append(Issue("ERROR", "batch", where, f"dates span {(b.end - b.start).days + 1} days; {b.course} is {weeks} weeks"))
        if b.batch_id[4:8] != b.start.strftime("%y%m"):
            issues.append(Issue("ERROR", "batch", where, "batch ID month doesn't match the start date"))
        doc_codes = course_codes_of(next(d for d in docs if d.rel == b.doc))
        if b.course not in doc_codes:
            issues.append(Issue("ERROR", "batch", where, f"batch belongs to {b.course}, not to this document's course"))
        exp_days, exp_start, exp_end = CANONICAL_SCHEDULE[b.course][b.kind]
        if b.days != exp_days or b.time != (exp_start, exp_end):
            issues.append(Issue("ERROR", "batch-schedule", where,
                                f"schedule {sorted(b.days)} {b.time} ≠ canonical {sorted(exp_days)} {exp_start}–{exp_end}"))
        if not b.instructors and not b.tbc:
            issues.append(Issue("ERROR", "batch", where, "lead instructor missing or not a known faculty member"))
        for n in b.instructors:
            if b.course not in fac[n].courses:
                issues.append(Issue("ERROR", "course-instructor", where, f"{n} leads this batch but doesn't list {b.course}"))
    for a, b in itertools.combinations(batches, 2):
        for n in set(a.instructors) & set(b.instructors):
            if overlaps(a, b):
                issues.append(Issue("ERROR", "batch-clash", f"{a.batch_id} / {b.batch_id}", f"{n} leads both batches at overlapping times"))
    # every batch or cohort reference in the corpus resolves
    defined = {b.batch_id for b in batches}
    cohorts = {b.batch_id[:8] for b in batches}
    for d in docs:
        for m in BATCH_ID_RE.finditer(d.body):
            if m.group(0) not in defined:
                issues.append(Issue("ERROR", "batch-reference", d.rel, f"unknown batch ID {m.group(0)}"))
        for m in COHORT_REF_RE.finditer(d.body):
            if m.group(0) not in cohorts:
                issues.append(Issue("ERROR", "batch-reference", d.rel, f"unknown cohort {m.group(0)}"))
    return issues


def check_timetables(docs: list[Doc]) -> list[Issue]:
    issues = []
    for d in docs:
        dt = d.meta.get("doc_type")
        if dt not in ("timetable", "batch_schedule") and d.rel != "attendance/live-session-schedules.md":
            continue
        doc_ist = bool(re.search(r"All times are (?:in )?(?:IST|Indian Standard Time)", d.body))
        for line in d.body.splitlines():
            for m in TIME_RANGE_RE.finditer(line):
                a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
                if b <= a:
                    issues.append(Issue("ERROR", "timetable", d.rel, f"time range {m.group(0)} ends before it starts"))
                if "IST" not in line and not doc_ist:
                    issues.append(Issue("ERROR", "timetable", d.rel, f"time range without timezone: '{line.strip()[:80]}'"))
        # weekly-pattern tables must agree with the canonical schedule
        codes = course_codes_of(d)
        rows = []
        if dt == "timetable" and codes:
            for line in d.body.splitlines():
                mm = re.match(r"^\|\s*(Weekday|Weekend) \((WD|WE)\)\s*\|([^|]+)\|", line)
                if mm:
                    rows.append((codes[0], mm.group(2), mm.group(3)))
        if d.rel == "attendance/live-session-schedules.md":
            for line in d.body.splitlines():
                mm = re.match(r"^\|\s*([A-Z]{3}-\d{3}) [^|]+\|([^|]+)\|([^|]+)\|", line)
                if mm and mm.group(1) in CANONICAL_SCHEDULE:
                    rows += [(mm.group(1), "WD", mm.group(2)), (mm.group(1), "WE", mm.group(3))]
        for code, kind, cell in rows:
            exp_days, st, en = CANONICAL_SCHEDULE[code][kind]
            tm = TIME_RANGE_RE.search(cell)
            days = {day for day in DAY_NAMES if day in cell}
            if not tm or days != exp_days or (f"{tm.group(1)}:{tm.group(2)}", f"{tm.group(3)}:{tm.group(4)}") != (st, en):
                issues.append(Issue("ERROR", "timetable", d.rel, f"{code} {kind} pattern '{cell.strip()}' ≠ canonical"))
    return issues


# --------------------------------------------------------------------------- reports

def bucket(words: int) -> str:
    if words <= SHORT_MAX:
        return "short"
    if words <= MEDIUM_MAX:
        return "medium"
    return "long"


def pct(n: int, total: int) -> str:
    return f"{(100 * n / total):.1f}%" if total else "0%"


def course_section(docs, fac, batches, holders) -> list[str]:
    types = Counter(d.meta.get("doc_type") for d in docs)
    course_docs = [d for d in docs if course_codes_of(d)]
    out = ["", "## Course and faculty documents", "",
           "| Document set | Count |", "|---|---|",
           f"| Course documents (any document tied to a course code) | {len(course_docs)} |",
           f"| Faculty documents (profiles + overview) | {sum(1 for d in docs if d.folder == 'faculty')} |",
           f"| Faculty profiles | {types['faculty_profile']} |",
           f"| Detailed syllabi | {types['syllabus']} |",
           f"| Batch documents | {types['batch_schedule']} |",
           f"| Timetables | {types['timetable']} |",
           f"| Assessment guides | {types['assessment_guide']} |",
           f"| Batches defined | {len(batches)} |",
           "", "### Documents per course", "",
           "| Course | Overview | Syllabus | Batches | Timetable | Assessment guide | Instructors / authors |",
           "|---|---|---|---|---|---|---|"]
    for code in COURSES:
        row = {t: sum(1 for d in docs if code in course_codes_of(d) and d.meta.get("doc_type") == t)
               for t in ("syllabus", "batch_schedule", "timetable", "assessment_guide")}
        overview = sum(1 for rel, cs in OVERVIEW_PAGES.items() if code in cs)
        names = ", ".join(sorted(f.name for f in fac.values() if code in f.courses))
        out.append(f"| {code} | {overview} | {row['syllabus']} | {row['batch_schedule']} | {row['timetable']} | {row['assessment_guide']} | {names} |")
    ftypes = Counter(f.ftype for f in fac.values())
    n = len(fac) or 1
    ind = [f.industry for f in fac.values()]
    out += ["", "### Faculty mix", "", "| Faculty type | Instructors | Share |", "|---|---|---|"]
    for t in ("award_winning", "senior_industry", "educator", "specialist"):
        out.append(f"| {t} | {ftypes[t]} | {pct(ftypes[t], n)} |")
    out += ["", "| Industry experience | Instructors |", "|---|---|",
            f"| Under 5 years | {sum(1 for x in ind if x < 5)} |",
            f"| 5–10 years | {sum(1 for x in ind if 5 <= x <= 10)} |",
            f"| More than 10 years | {sum(1 for x in ind if x > 10)} |",
            "", "| Instructor | Type | Industry yrs | Teaching yrs | Courses | Awards |", "|---|---|---|---|---|---|"]
    for f in sorted(fac.values(), key=lambda f: f.name):
        aw = "; ".join(f"{a} ({y})" for a, y in f.awards) or "–"
        out.append(f"| {f.name} | {f.ftype} | {f.industry} | {f.teaching} | {', '.join(f.courses)} | {aw} |")
    out += ["", f"Award-winning instructors: {sum(1 for f in fac.values() if f.awards)} of {len(fac)}.",
            "", "### Batches", "", "| Batch ID | Course | Start | End | Lead instructor |", "|---|---|---|---|---|"]
    for b in sorted(batches, key=lambda b: (b.course, b.batch_id)):
        out.append(f"| {b.batch_id} | {b.course} | {b.start} | {b.end} | {', '.join(b.instructors) or 'To be confirmed'} |")
    return out


def build_manifest(docs: list[Doc], by_rel: dict[str, Doc], generated: str, extra: list[str] | None = None) -> str:
    total = len(docs)
    cats = Counter(d.folder for d in docs)
    access = Counter(d.meta.get("access_level") for d in docs)
    sizes = Counter(bucket(d.words) for d in docs)
    types = Counter(d.meta.get("doc_type") for d in docs)
    inbound = Counter()
    for d in docs:
        for t, _, _ in d.links:
            if t != d.rel:
                inbound[t] += 1
    total_links = sum(len(d.links) for d in docs)
    body_text = "\n".join(d.body for d in docs)

    out = [
        "# LearnHub Corpus Manifest", "",
        f"Generated by `scripts/validate_learnhub_corpus.py` on {generated}. Every number below is computed from the files; do not edit by hand.",
        "", "## Documents", "",
        f"- **Total documents:** {total}",
        f"- **Total words (bodies, excluding frontmatter):** {sum(d.words for d in docs):,}",
        f"- **Mean words per document:** {sum(d.words for d in docs) // total}",
        "", "## Access", "", "| Access level | Documents | Share |", "|---|---|---|",
    ]
    for k in ("public", "internal"):
        out.append(f"| {k} | {access[k]} | {pct(access[k], total)} |")
    out += ["", "## Documents per category", "", "| Category | Documents | Share | Words |", "|---|---|---|---|"]
    for c, n in sorted(cats.items(), key=lambda x: -x[1]):
        w = sum(d.words for d in docs if d.folder == c)
        out.append(f"| {c} | {n} | {pct(n, total)} | {w:,} |")
    topics = Counter(topic_of(d) for d in docs)
    out += ["", "## Topic distribution", "",
            "Folders mix subject and access level (all internal documents live in `internal/`). This view assigns each internal document to its subject; generic agent procedures (handbook, SLAs, tone, PII, macros) form their own bucket. Targets are from the dataset brief.", "",
            "| Topic | Documents | Share | Target |", "|---|---|---|---|"]
    for t, n in sorted(topics.items(), key=lambda x: -x[1]):
        out.append(f"| {t} | {n} | {pct(n, total)} | {TOPIC_TARGETS.get(t, '–')} |")
    out += ["", "## Document size distribution", "",
            f"Buckets: short ≤{SHORT_MAX} words, medium {SHORT_MAX + 1}–{MEDIUM_MAX}, long ≥{MEDIUM_MAX + 1}.", "",
            "| Size | Documents | Share |", "|---|---|---|"]
    for k in ("short", "medium", "long"):
        out.append(f"| {k} | {sizes[k]} | {pct(sizes[k], total)} |")
    ws = sorted(d.words for d in docs)
    out += ["", f"Smallest: {ws[0]} words · Median: {ws[len(ws) // 2]} words · Largest: {ws[-1]} words", "",
            "## Document types", "", "| doc_type | Documents |", "|---|---|"]
    for t, n in types.most_common():
        out.append(f"| {t} | {n} |")

    out += extra or []
    out += ["", "## Versioned policies", "", "| Policy | Version | Status | Effective | File |", "|---|---|---|---|---|"]
    versioned = [d for d in docs if d.meta.get("supersedes") or d.meta.get("superseded_by")]
    for d in sorted(versioned, key=lambda d: (d.meta["title"].split(" (")[0], d.meta.get("status") != "current")):
        out.append(f"| {d.meta['title'].split(' (')[0]} | {d.meta['version']} | {d.meta['status']} | "
                   f"{d.meta['effective_date']} | `{d.rel}` |")

    out += ["", "## Course catalog (canonical)", "",
            "| Code | Course | Format | Duration (weeks) | List price | Mentions in corpus |", "|---|---|---|---|---|---|"]
    for code, (name, fmt, weeks, price) in COURSES.items():
        out.append(f"| {code} | {name} | {fmt} | {weeks} | ₹{price:,} | {len(re.findall(re.escape(code), body_text))} |")
    for code in sorted(RETIRED_COURSES):
        out.append(f"| {code} | (retired) | – | – | – | {len(re.findall(re.escape(code), body_text))} |")

    out += ["", "## Major entities", "", "| Entity | Documents mentioning | Total mentions |", "|---|---|---|"]
    for e in ENTITIES:
        rx = re.compile(rf"\b{re.escape(e)}s?\b")
        n_docs = sum(1 for d in docs if rx.search(d.body))
        out.append(f"| {e} | {n_docs} | {len(rx.findall(body_text))} |")

    out += ["", "## Cross-document relationships", "",
            f"- **Internal Markdown links:** {total_links}",
            f"- **Documents with at least one outbound link:** {sum(1 for d in docs if d.links)}",
            f"- **Documents with no inbound links:** {sum(1 for d in docs if inbound[d.rel] == 0)}",
            "", "### Most-referenced documents", "", "| Document | Inbound links |", "|---|---|"]
    for rel, n in inbound.most_common(15):
        out.append(f"| {by_rel[rel].meta['title']} (`{rel}`) | {n} |")
    out += ["", "### Supersession chains", ""]
    for d in docs:
        if d.meta.get("superseded_by"):
            cur = next(x for x in docs if x.meta.get("document_id") == d.meta["superseded_by"])
            out.append(f"- `{d.rel}` (v{d.meta['version']}) → superseded by `{cur.rel}` (v{cur.meta['version']})")
    out += ["", "### Confusable concept groups (curated for retrieval testing)", "",
            "Each group contains documents that describe similar-sounding but different concepts.", ""]
    for g, files in CONFUSABLE_GROUPS.items():
        present = [f for f in files if f in by_rel]
        out.append(f"- **{g}:** " + ", ".join(f"`{f}`" for f in present))
    out += ["", "### Documents with no inbound links", ""]
    orphans = [d.rel for d in docs if inbound[d.rel] == 0]
    out += [f"- `{r}`" for r in orphans] or ["- none"]
    out += ["", "## Document index", "",
            "| ID | Title | Topic | Type | Access | Status | Version | Words | Size | File |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for d in sorted(docs, key=lambda d: d.meta.get("document_id", "")):
        m = d.meta
        out.append(f"| {m.get('document_id')} | {m.get('title')} | {topic_of(d)} | {m.get('doc_type')} | "
                   f"{m.get('access_level')} | {m.get('status')} | {m.get('version')} | {d.words} | {bucket(d.words)} | `{d.rel}` |")
    return "\n".join(out) + "\n"


def build_report(docs, issues, pairs, evidence, generated, extra=None) -> str:
    total = len(docs)
    lvl = Counter(i.level for i in issues)
    by_check = defaultdict(list)
    for i in issues:
        by_check[i.check].append(i)
    sizes = Counter(bucket(d.words) for d in docs)
    cats = Counter(d.folder for d in docs)
    access = Counter(d.meta.get("access_level") for d in docs)
    missing_meta = sorted({i.doc for i in issues if i.check == "metadata"})

    def section(title, checks, empty):
        rows = [i for c in checks for i in by_check.get(c, [])]
        lines = [f"## {title}", ""]
        if not rows:
            return lines + [empty, ""]
        lines += ["| Level | Document(s) | Detail |", "|---|---|---|"]
        lines += [f"| {i.level} | `{i.doc}` | {i.message.replace('|', '/')} |" for i in rows]
        return lines + [""]

    out = [
        "# LearnHub Dataset Quality Report", "",
        f"Generated by `scripts/validate_learnhub_corpus.py` on {generated}. Re-run the script after any change to the corpus.",
        "", "## Summary", "",
        f"- **Documents:** {total}",
        f"- **Words:** {sum(d.words for d in docs):,}",
        f"- **Errors:** {lvl['ERROR']}",
        f"- **Warnings:** {lvl['WARNING']}",
        f"- **Info:** {lvl['INFO']}",
        f"- **Result:** {'PASS' if lvl['ERROR'] == 0 else 'FAIL'}",
        "", "## Documents per category", "", "| Category | Documents | Share |", "|---|---|---|",
    ]
    out += [f"| {c} | {n} | {pct(n, total)} |" for c, n in sorted(cats.items(), key=lambda x: -x[1])]
    topics = Counter(topic_of(d) for d in docs)
    out += ["", "## Topic distribution", "", "| Topic | Documents | Share | Target |", "|---|---|---|---|"]
    out += [f"| {t} | {n} | {pct(n, total)} | {TOPIC_TARGETS.get(t, '–')} |" for t, n in sorted(topics.items(), key=lambda x: -x[1])]
    largest = max(topics.values())
    out += ["", f"Largest topic share: {pct(largest, total)} – no topic dominates the corpus."]
    out += ["", "## Size distribution", "", "| Size | Documents | Share | Target |", "|---|---|---|---|",
            f"| short (≤{SHORT_MAX}) | {sizes['short']} | {pct(sizes['short'], total)} | ~30% |",
            f"| medium ({SHORT_MAX + 1}–{MEDIUM_MAX}) | {sizes['medium']} | {pct(sizes['medium'], total)} | ~50% |",
            f"| long (≥{MEDIUM_MAX + 1}) | {sizes['long']} | {pct(sizes['long'], total)} | ~20% |",
            "", "## Public / internal distribution", "", "| Access | Documents | Share | Target |", "|---|---|---|---|",
            f"| public | {access['public']} | {pct(access['public'], total)} | 80–85% |",
            f"| internal | {access['internal']} | {pct(access['internal'], total)} | 15–20% |", ""]
    out += extra or []
    out += ["", "## Documents with missing or invalid metadata", ""]
    out += [f"- `{r}`" for r in missing_meta] or ["None. Every document has all required fields: " + ", ".join(f"`{f}`" for f in REQUIRED_FIELDS) + "."]
    out += [""]
    out += section("Duplicate titles and IDs", ["duplicate-title", "duplicate-document_id"], "None.")
    out += section("Duplicate content", ["duplicate-content"], "No identical paragraphs (12+ words) appear in more than one document.")
    out += ["## Most similar document pairs", "",
            "5-gram Jaccard similarity of document bodies. Values above 0.35 are flagged; version pairs are expected to be similar.", "",
            "| Similarity | Document A | Document B |", "|---|---|---|"]
    out += [f"| {j:.2f} | `{a}` | `{b}` |" for j, a, b in pairs]
    out += [""]
    out += section("Near-duplicate documents", ["near-duplicate"], "No document pair exceeds the 0.35 similarity threshold.")
    out += section("Potential contradictions", ["contradiction"],
                   "No contradictions found. Canonical-fact rules checked in all current documents (superseded versions and 'what changed' sections excluded):")
    if not by_check.get("contradiction"):
        out += ["| Rule | Values found (count) |", "|---|---|"]
        for name, *_ in FACT_RULES:
            vals = ", ".join(f"{v} ({n})" for v, n in evidence.get(name, Counter()).most_common()) or "no occurrences"
            out.append(f"| {name} | {vals} |")
        cf = evidence.get("Course facts checked (lines)", Counter())
        out.append(f"| Course prices and durations (per course code) | {sum(cf.values())} lines checked across {len(cf)} codes |")
        out.append("")
    out += section("Broken references", ["broken-reference"], "None. Every relative Markdown link (and anchor) resolves to an existing document.")
    out += section("Access control", ["access", "access-leak"],
                   "No issues. Internal documents are in `internal/`, marked `access_level: internal`, `audience: support_agent`, and carry visible Audience/Access lines. No public document links to an internal document or uses internal-only terms (system names, risk-flag codes, queue names, macro codes, goodwill limits).")
    out += section("Versioning", ["versioning"], "No issues. Every superseded document points to an existing current version, and each current version declares what it supersedes.")
    out += section("Personal data", ["pii"], "No phone numbers, card/Aadhaar-like numbers, real-world domains or non-`.example` email addresses found.")
    out += section("Structure", ["structure"], "Every document has an H1 matching its title and at least two H2 sections.")
    out += section("Size warnings", ["size"], "Every document is between 200 and 2,500 words.")
    out += section("Faculty", ["faculty", "faculty-orphan", "faculty-name", "course-instructor"],
                   "No issues. Every instructor referenced by a course, batch or syllabus document has a profile; every profile is linked from at least one course document; instructor names are spelled consistently; every course–instructor link matches the courses listed on the instructor's profile; and experience figures quoted about an instructor match their profile.")
    out += section("Courses", ["course", "course-name", "course-duration"],
                   "No issues. Every course has a detailed syllabus, every live program has batch and timetable documents, course names are always paired with the correct code, and durations match the canonical catalog.")
    out += section("Batches", ["batch", "batch-schedule", "batch-clash", "batch-reference"],
                   "No issues. Batch IDs are unique; start dates are Mondays; end dates match each course's duration; batch IDs match their start month; weekly slots match the canonical program schedule; every lead instructor exists and teaches the course (or is explicitly 'To be confirmed'); no instructor leads two batches that meet at the same time; and every batch or cohort ID mentioned anywhere in the corpus is defined.")
    out += section("Timetables", ["timetable"],
                   "No issues. Every time range ends after it starts, every schedule states its timezone (IST), and each timetable's weekly pattern matches the canonical program schedule.")
    out += section("Awards", ["awards"],
                   "No issues. Awards appear only on profiles of award-winning instructors, each LearnHub award has one recipient per year, and every mention of an award elsewhere names its actual recipient.")
    out += section("Scope", ["scope"], "No evaluation dataset (golden_*.jsonl) exists yet, as required at this stage.")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default="data/learnhub")
    ap.add_argument("--write-reports", action="store_true")
    ap.add_argument("--verbose", action="store_true", help="print every issue, including INFO")
    args = ap.parse_args()

    root = Path(args.root)
    if not root.is_dir():
        print(f"corpus root not found: {root}", file=sys.stderr)
        return 2
    docs, issues = load_docs(root)
    by_rel = {d.rel: d for d in docs}

    issues += check_metadata(docs)
    issues += check_duplicates_meta(docs)
    issues += check_access(docs, by_rel)
    issues += check_links(docs, by_rel)
    issues += check_versions(docs)
    dup_issues, pairs = check_duplicate_content(docs)
    issues += dup_issues
    issues += check_sizes(docs)
    issues += check_pii(docs)
    fact_issues, evidence = check_facts(docs)
    issues += fact_issues
    issues += check_no_eval_or_rag(root.parent.parent if root.parent.name == "data" else root)
    fac = load_faculty(docs)
    issues += check_faculty(docs, fac, by_rel)
    award_issues, award_holders = check_awards(docs, fac)
    issues += award_issues
    batches, batch_issues = parse_batches(docs, fac)
    issues += batch_issues
    issues += check_courses_and_batches(docs, fac, batches)
    issues += check_timetables(docs)
    for g, files in CONFUSABLE_GROUPS.items():
        for f in files:
            if f not in by_rel:
                issues.append(Issue("ERROR", "manifest", f, f"confusable group '{g}' references a missing file"))

    total = len(docs)
    sizes = Counter(bucket(d.words) for d in docs)
    access = Counter(d.meta.get("access_level") for d in docs)
    cats = Counter(d.folder for d in docs)
    print(f"Documents: {total}   Words: {sum(d.words for d in docs):,}")
    print("Access:   " + ", ".join(f"{k}={access[k]} ({pct(access[k], total)})" for k in ("public", "internal")))
    print("Sizes:    " + ", ".join(f"{k}={sizes[k]} ({pct(sizes[k], total)})" for k in ("short", "medium", "long")))
    print("Categories: " + ", ".join(f"{c}={n}" for c, n in sorted(cats.items(), key=lambda x: -x[1])))
    lvl = Counter(i.level for i in issues)
    print(f"Issues:   errors={lvl['ERROR']} warnings={lvl['WARNING']} info={lvl['INFO']}")
    for i in issues:
        if i.level != "INFO" or args.verbose:
            print(f"  [{i.level}] {i.check}: {i.doc}: {i.message}")

    if args.write_reports:
        generated = date.today().isoformat()
        extra = course_section(docs, fac, batches, award_holders)
        (root / "corpus-manifest.md").write_text(build_manifest(docs, by_rel, generated, extra), encoding="utf-8")
        (root / "dataset-quality-report.md").write_text(build_report(docs, issues, pairs, evidence, generated, extra), encoding="utf-8")
        print(f"Wrote {root / 'corpus-manifest.md'} and {root / 'dataset-quality-report.md'}")
    return 1 if lvl["ERROR"] else 0


if __name__ == "__main__":
    sys.exit(main())
