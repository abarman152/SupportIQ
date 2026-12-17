---
document_id: LH-CRS-015
title: Generative AI Engineering — Detailed Syllabus
category: courses
doc_type: syllabus
audience: learner
access_level: public
version: "2.0"
status: current
effective_date: 2026-05-01
owner: Academic Operations
course_code: GAI-401
---

# Generative AI Engineering — Detailed Syllabus

GAI-401 runs for **16 weeks** with two 2-hour live sessions a week (32 sessions), followed by the proctored final assessment. This syllabus applies to cohorts starting on or after 1 May 2026 (course version 2.0). Course overview and entry requirements are on the [course page](generative-ai-engineering.md); grading and assignment details are in the [GAI-401 Assessment Guide](generative-ai-engineering-assessment-guide.md).

Assignments marked **(AI assistance permitted)** allow AI coding assistants, as described in the [Academic Integrity Policy](../policies/academic-integrity-policy.md). All others must be your own work.

## Module 1 — LLM Fundamentals (Weeks 1–3, Sessions 1–6)

### 1.1 How language models work, for engineers

- Tokens, context windows and why they matter for cost
- Sampling: temperature, top-p and determinism
- What models are good and bad at: a practical tour of failure modes

### 1.2 Prompting as engineering

- System instructions, examples and output formats
- Structured outputs with JSON schemas and validation
- Prompt versioning and regression testing

### 1.3 Cost and latency

- Estimating cost per request and per 1,000 requests
- Streaming, caching and batching
- Choosing between larger and smaller models

**Assignment 1** (due end of week 2): a structured-extraction service that turns support emails into validated JSON.

## Module 2 — Retrieval and RAG (Weeks 4–6, Sessions 7–12)

### 2.1 Embeddings and vector search

- What embeddings capture, and what they miss
- Vector indexes and approximate nearest-neighbour search
- Storing vectors in a relational database with a vector extension versus a dedicated vector database

### 2.2 Preparing documents

- Structure-aware chunking and chunk overlap
- Keeping section titles and metadata with each chunk
- Re-indexing when documents change

### 2.3 Better retrieval

- Keyword search (BM25) and why it still matters
- Hybrid retrieval and reciprocal rank fusion
- Cross-encoder reranking
- Metadata filters, including access control

### 2.4 Grounded answers

- Citing sources in generated answers
- Refusing when evidence is weak
- Checking that an answer is supported by its sources

**Assignment 2** (due end of week 4): a chunking and embedding experiment comparing three chunk sizes. **(AI assistance permitted)**

**Assignment 3** (due end of week 6): a document question-answering system over a provided help centre, with citations and refusals.

## Module 3 — Evaluation (Weeks 7–9, Sessions 13–18)

This module is taught in both the weekday and weekend batch by guest instructor [Ananya Mehta](../faculty/ananya-mehta.md), whose research focuses on evaluating retrieval and language systems.

### 3.1 Test sets

- Building a representative question set from real user queries
- Including unanswerable and adversarial questions
- Versioning test sets alongside code

### 3.2 Metrics

- Retrieval metrics: recall@k and mean reciprocal rank
- Answer metrics: correctness, faithfulness and citation accuracy
- Latency and cost as first-class metrics

### 3.3 Models as judges

- Designing judge prompts and scoring rubrics
- Calibrating a judge against human labels and reporting agreement
- Known biases of automated judges

### 3.4 Evaluation in the development workflow

- Running evaluations on every change
- Setting tolerances and blocking regressions
- Ablation studies

**Assignment 4** (due end of week 8): a versioned test set and evaluation script for your Assignment 3 system.

**Assignment 5** (due end of week 9): calibrate an automated faithfulness judge against 30 answers you label by hand, and report agreement.

## Module 4 — Agents, Tools and Safety (Weeks 10–12, Sessions 19–24)

### 4.1 Tool use

- Function calling and tool schemas
- Planning, looping and stopping conditions
- Handling tool errors and timeouts

### 4.2 Agents with approvals

- Deciding which actions need human approval
- Audit logs and traceability
- Case studies of agent failures in customer support

### 4.3 Safety and security

- Prompt injection, including instructions hidden in retrieved documents
- Guardrails for inputs and outputs
- Protecting personal data in prompts and logs

**Assignment 6** (due end of week 11): a support agent that can look up orders and draft refunds, with a mandatory approval step. **(AI assistance permitted)**

**Assignment 7** (due end of week 12): red-team another learner's Assignment 3 system for prompt injection and write a short report with fixes.

The capstone proposal is due at the end of week 12.

## Module 5 — Capstone and Deployment (Weeks 13–16, Sessions 25–32)

### 5.1 Building the capstone (Weeks 13–15)

- Checkpoint 1 in week 13: architecture and evaluation plan
- Checkpoint 2 in week 14: working prototype with a first evaluation run
- Deployment, tracing and cost tracking in week 15

### 5.2 Demo day (Week 16)

- Capstone demos are held in the final week's scheduled live sessions
- Each learner presents for 10 minutes, including their evaluation results
- A learner who can't attend may submit a recorded 10-minute demo within 48 hours, with mentor approval

The proctored final assessment opens at the start of week 16. Capstone evaluation criteria are in the [GAI-401 Assessment Guide](generative-ai-engineering-assessment-guide.md).

## Tools used throughout

Python, a web framework for APIs, a relational database with a vector extension, a reranking model, an evaluation toolkit and tracing – all available in LearnHub Labs. Model calls are covered by the monthly API allowance described on the [course page](generative-ai-engineering.md).
