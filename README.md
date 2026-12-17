<div align="center">

# SupportIQ

**A retrieval-augmented support assistant with a built-in evaluation harness.**

Answers customer-support questions from a company's own help documents, shows the passages it used, and scores every change to retrieval against a 326-question test set.

![Python](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/packaging-uv-DE5FE9)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C)
![Chroma](https://img.shields.io/badge/vector%20store-Chroma-FF6446)
![OpenAI](https://img.shields.io/badge/LLM-OpenAI-412991?logo=openai&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)

[Quick start](#quick-start) · [Architecture](#architecture) · [Evaluation](#evaluation) · [Configuration](#configuration) · [Docs](#documentation) · [Roadmap](#roadmap)

</div>

---

## Contents

- [The problem](#the-problem)
- [Features](#features)
- [Architecture](#architecture)
- [Quick start](#quick-start)
- [Usage](#usage)
- [Configuration](#configuration)
- [Evaluation](#evaluation)
- [Project structure](#project-structure)
- [Tech stack](#tech-stack)
- [Development](#development)
- [Limitations](#limitations)
- [Security considerations](#security-considerations)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [Documentation](#documentation)

## The problem

Support teams answer the same questions every day: course fees, refund rules, exam dates, certificate corrections. The answers already exist in help-centre articles and internal SOPs, but finding the right paragraph takes time, and a generic chatbot will confidently invent policies that don't exist.

SupportIQ answers **only from the company's documents** and shows its sources. Every change to how documents are split or retrieved is **measured** before it ships, so quality can be shown with numbers instead of assumed.

**In:** a learner or agent question in plain English or Hinglish, plus the conversation so far.
**Out:** an answer grounded in retrieved passages, with those passages shown for checking.

The current corpus is **LearnHub**, a fictional online-learning company: 200 Markdown documents in 16 folders (courses, payments, refunds, exams, certificates, internal SOPs and more).

## Features

| Capability | What it means |
|---|---|
| **Grounded answers** | Retrieves the 25 most relevant passages and answers from them, saying so when the documents don't cover the question |
| **Visible sources** | The chat UI shows every retrieved passage and its file next to the answer |
| **Follow-up questions** | Earlier questions in the conversation are used for retrieval, so "and the fee for that?" still works |
| **Retrieval scoring** | MRR, nDCG@10 and keyword coverage on 326 questions in 18 categories |
| **Answer scoring** | An LLM judge rates accuracy, completeness and relevance from 1 to 5 against reference answers |
| **Traceable experiments** | Every evaluation run is saved with the exact settings and index it used, and runs against a stale index are flagged |
| **One-line experiments** | Change chunk size or K from the command line without editing code |
| **Data validation** | Scripts check the corpus and test sets for broken references, duplicates and inconsistent facts |

## Architecture

```mermaid
flowchart LR
    subgraph Indexing["Indexing · supportiq ingest"]
        KB[("data/learnhub<br/>200 Markdown docs")] --> L[Load + tag doc_type] --> C["Chunk<br/>2500 chars · 200 overlap"] --> E["Embed<br/>text-embedding-3-large"]
    end
    E --> DB[("Chroma<br/>storage/vector_db")]

    subgraph Answering["Answering · supportiq chat"]
        Q([User question]) --> R["Retrieve top 25"] --> P[Prompt + context] --> LLM["gpt-5.4-nano"] --> A([Answer + sources])
    end
    DB -. similarity search .-> R

    subgraph Evaluation["Evaluation · supportiq eval / dashboard"]
        T[("326 test questions")] --> M["MRR · nDCG · coverage"]
        T --> J["LLM judge<br/>accuracy · completeness · relevance"]
        M --> S[("results/runs/*.json")]
        J --> S
    end
    R -. reused .-> M
    A -. reused .-> J
```

| Component | Module | Responsibility |
|---|---|---|
| Config | `supportiq.config` | The only place for paths, models, chunk size and K |
| Ingest | `supportiq.ingest` | Load documents → split into chunks → embed → write Chroma + manifest |
| RAG | `supportiq.rag` | Retrieve chunks, build the prompt, call the LLM |
| Evaluation | `supportiq.evaluation` | Test set, metrics, LLM judge, run records |
| UI | `supportiq.ui` | Gradio chat app and evaluation dashboard |
| CLI | `supportiq.cli` | The `supportiq` command |

Evaluation calls the **same** retrieval and answer functions as the chat app, so scores reflect what users actually get. Request flow, module dependencies, data models and design decisions are in [docs/architecture.md](docs/architecture.md).

## Quick start

**Prerequisites:** Python 3.12+, [uv](https://docs.astral.sh/uv/getting-started/installation/), and an OpenAI API key.

1. Clone and install:

```bash
git clone https://github.com/abarman152/SupportIQ.git && cd SupportIQ
```

```bash
uv sync
```

2. Add your API key:

```bash
cp .env-example .env
```

Then set `OPENAI_API_KEY` in `.env`.

3. Build the vector store (409 chunks at the default settings, a few cents of embedding calls):

```bash
uv run supportiq ingest
```

4. Start chatting:

```bash
uv run supportiq chat
```

Try questions like *"What is the list price of Cloud Engineering Fundamentals?"*, *"How do I get a refund after the batch has started?"* or *"Certificate me naam galat hai, kaise theek karein?"*

## Usage

| Command | What it does |
|---|---|
| `uv run supportiq ingest` | Rebuild `storage/vector_db` from `data/learnhub` and write the index manifest |
| `uv run supportiq chat` | Open the chat UI, with retrieved context beside each answer |
| `uv run supportiq dashboard` | Open the evaluation dashboard: score cards and per-category charts |
| `uv run supportiq eval --retrieval` | Run the retrieval suite in the terminal and save a run record |
| `uv run supportiq eval --answers` | Run the answer suite with the LLM judge and save a run record |
| `uv run supportiq eval --test 7` | Evaluate one question in detail: retrieval scores, answer and judge feedback |
| `uv run supportiq config` | Print the current settings and the settings the index was built with |

## Configuration

All settings live in [`src/supportiq/config.py`](src/supportiq/config.py). Indexing, answering and evaluation all read from it, so they can't drift apart.

| Setting | Default | Override for one run |
|---|---|---|
| Embedding model | `text-embedding-3-large` (3,072 dims) | — |
| Answer model | `gpt-5.4-nano` (config sets temperature 0, see [Limitations](#limitations)) | — |
| Judge model | `gpt-5.4-nano` | — |
| Chunk size / overlap | 2500 / 200 characters | `SUPPORTIQ_CHUNK_SIZE`, `SUPPORTIQ_CHUNK_OVERLAP` |
| Chunks retrieved (K) | 25 | `SUPPORTIQ_RETRIEVAL_K` |
| nDCG cutoff | top 10 | — |

| Environment variable | Required | Purpose |
|---|---|---|
| `OPENAI_API_KEY` | Yes | Embeddings, answers and the judge |
| `HF_TOKEN` | No | Only for Hugging Face models in the exploration notebooks |

Try other settings without editing any file:

```bash
export SUPPORTIQ_CHUNK_SIZE=1000 SUPPORTIQ_RETRIEVAL_K=10 && uv run supportiq ingest && uv run supportiq eval --retrieval
```

## Evaluation

**Test set:** [`data/evaluation/rag_test_v2.jsonl`](data/evaluation/rag_test_v2.jsonl), 326 questions in 18 categories. The categories include direct facts, paraphrases, multi-document, multi-hop, comparisons, time-dependent versions, Hinglish, access control and 30 questions with no answer in the documents.

| Metric | Measures | Target (amber / green) |
|---|---|---|
| **MRR** | How high the first chunk containing each expected keyword ranks | 0.75 / 0.90 |
| **nDCG@10** | How well matching chunks are ordered within the top 10 | 0.75 / 0.90 |
| **Keyword coverage** | Share of expected keywords found anywhere in the 25 chunks | 75% / 90% |
| **Accuracy** | Factual agreement with the reference answer (judge, 1–5) | 4.0 / 4.5 |
| **Completeness** | Covers everything in the reference answer (judge, 1–5) | 4.0 / 4.5 |
| **Relevance** | Answers the question without padding (judge, 1–5) | 4.0 / 4.5 |

### Results

Settings comparison (ablation) on 326 questions, December 2026. Best values in **bold**.

| Chunk / overlap | K | MRR | nDCG | Coverage | Accuracy | Completeness | Relevance |
|---|---|---|---|---|---|---|---|
| 500 / 200 | 5 | 0.576 | 0.612 | 74.8% | – | – | – |
| 1000 / 200 | 10 | 0.613 | 0.645 | 82.8% | 3.97 | 3.56 | 4.18 |
| 1000 / 200 | 15 | 0.614 | 0.645 | 84.5% | – | – | – |
| 1000 / 200 | 20 | 0.615 | 0.645 | 86.7% | – | – | – |
| 1000 / 200 | 25 | 0.616 | 0.645 | 87.3% | 4.15 | 3.74 | 4.31 |
| 1000 / 200 | 30 | 0.616 | 0.645 | 87.9% | – | – | – |
| **2500 / 200** | **25** | **0.664** | **0.680** | **88.9%** | **4.26** | **3.86** | **4.34** |

– means the answer suite wasn't run for that setting. Two earlier runs are left out because their numbers don't match the settings recorded for them. See [results/evaluation_results.md](results/evaluation_results.md).

**What the numbers show:**
- **Chunk size matters more than K.** Going from 1000 to 2500 characters raised MRR by 0.049. Raising K from 10 to 30 raised it by 0.003.
- **More chunks add coverage, not ranking.** Coverage rose from 82.8% to 87.9% as K went from 10 to 30, while nDCG stayed flat.
- **Answers reach amber, ranking doesn't.** Accuracy and relevance pass 4.0. MRR, nDCG and completeness are the next targets.

Metric definitions, the experiment loop and the run-record format are in [docs/evaluation.md](docs/evaluation.md).

## Project structure

```
SupportIQ/
├── src/supportiq/              installable package: all application code
│   ├── config.py               paths, models and tuning settings
│   ├── embeddings.py           shared embedding model
│   ├── ingest/                 loader → chunker → indexer
│   ├── rag/                    retriever, prompts, answer
│   ├── evaluation/             dataset, metrics, judge, runner
│   ├── ui/                     chat_app, eval_dashboard (Gradio)
│   └── cli.py                  `supportiq` command
├── data/
│   ├── learnhub/               knowledge base: 200 docs in 16 folders
│   └── evaluation/             test sets (rag_test_v2.jsonl is in use)
├── storage/vector_db/          generated Chroma index + manifest (git-ignored)
├── results/
│   ├── evaluation_results.md   comparison of all runs
│   └── runs/                   one JSON record per evaluation run
├── notebooks/                  exploration (01 chunking, 02 retriever, 03 evaluation)
├── tests/                      pytest unit tests
├── scripts/                    corpus and test-set validators
└── docs/                       architecture, evaluation and development guides
```

## Tech stack

| Layer | Choice | Why |
|---|---|---|
| Packaging | **uv**, `src/` layout | Fast, reproducible installs from `uv.lock`; the package imports the same way from the CLI, tests and notebooks |
| Orchestration | **LangChain** | Standard loaders, text splitters and vector-store interfaces, so components can be swapped without rewrites |
| Vector store | **Chroma** (local, persistent) | No server to run during prototyping; the plan is PostgreSQL + pgvector (see [Roadmap](#roadmap)) |
| Embeddings | **OpenAI text-embedding-3-large** | 3,072-dimension vectors; replaced the MiniLM model used in early exploration |
| LLM | **gpt-5.4-nano** | Low cost per query, which matters when every evaluation run answers 326 questions |
| Judge | **litellm** + Pydantic structured output | Provider-agnostic calls; the judge must return a validated schema |
| UI | **Gradio** | Chat and dashboard UIs in a few dozen lines each |
| Testing | **pytest** | Unit tests for metrics, data loading and chunking, with no API calls |

## Development

```bash
uv sync
```

```bash
uv run pytest
```

```bash
python3 scripts/validate_learnhub_corpus.py
```

```bash
python3 scripts/validate_rag_test_v2.py
```

Conventions:
- **Settings go only in `config.py`.** Modules read `config.X` and never define their own values.
- **No work at import time.** Models, clients and the vector store are created lazily, so imports and tests run offline.
- **Notebooks explore, the package ships.** Notebook 03 imports `supportiq`. Notebooks 01 and 02 keep their own MiniLM scratch index in `notebooks/vector_db`, so they can't touch `storage/vector_db`.
- **Diagrams are Mermaid,** stored next to the code they describe and updated in the same pull request.

Full guide: [docs/development.md](docs/development.md).

## Limitations

- **Retrieval is vector-only.** There's no keyword (BM25) search and no reranker, so exact codes like `CEF-201` can rank below semantically similar passages.
- **Ranking is below target.** MRR is 0.664 against a 0.75 target: the right chunk is often retrieved but not ranked first.
- **Answers don't cite inline.** Sources appear in the UI panel, but the answer text doesn't say which passage supports which sentence.
- **The keyword metrics are literal.** A chunk that paraphrases an expected keyword counts as a miss.
- **Temperature 0 isn't applied.** `config.py` sets it, but LangChain drops the temperature parameter for GPT-5 models (the client reports `temperature=None`), so answers can vary between runs.
- **The judge shares the answer model.** `gpt-5.4-nano` both answers and judges, which can bias scores upwards.
- **The system prompt names the wrong company.** It says SupportIQ while the documents describe LearnHub.
- **Latency and cost per query haven't been measured yet.**

## Security considerations

- **Secrets:** API keys live in `.env`, which is git-ignored. `.env-example` lists the variable names only. GitHub push protection is on for the repository.
- **Access control is not enforced yet.** 30 of the 200 documents are marked `access_level: internal` (agent SOPs), and they are indexed and retrievable by anyone using the chat. Don't expose this build to learners until retrieval filters on access level.
- **Prompt injection:** retrieved text is placed directly in the system prompt. The corpus is trusted today, but user-uploaded or web content would need sanitising and stricter instructions.
- **Personal data:** the corpus is synthetic. `scripts/validate_learnhub_corpus.py` includes a PII check to run before adding real documents.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Missing credentials` / `OpenAIError` | No API key loaded | Set `OPENAI_API_KEY` in `.env` at the project root |
| Dimension mismatch error from Chroma | The index was built with a different embedding model | Run `uv run supportiq ingest` |
| Scores don't change after editing settings | The index wasn't rebuilt, or the dashboard was left running | Re-run `ingest`, restart the dashboard, check `index_matches_settings` in the run file |
| Empty or irrelevant retrieved context | `storage/vector_db` is missing or empty | Run `uv run supportiq ingest` and check the vector count it prints |
| `ModuleNotFoundError: supportiq` | Package not installed in this environment | Run `uv sync` and use `uv run …` |

## Roadmap

From the [project brief](SupportIQ_Project.md), in priority order:

1. **Hybrid retrieval + reranker:** BM25 alongside vectors, then a cross-encoder reranker, to push MRR past 0.75.
2. **Access control:** filter retrieval by `access_level`, so learners never see internal SOPs.
3. **Cited answers and refusals:** sentence-level citations and an explicit refusal when nothing relevant is retrieved.
4. **CI evaluation gate:** run the retrieval suite on every pull request and block merges that lower scores.
5. **Production stack:** PostgreSQL + pgvector, tracing, caching, rate limits, Docker and a public demo.

## Documentation

| Document | Contents |
|---|---|
| [docs/architecture.md](docs/architecture.md) | System, indexing, request and evaluation diagrams; module map; data models; design decisions |
| [docs/evaluation.md](docs/evaluation.md) | Metric definitions, targets, experiment loop, run-record format, debugging low scores |
| [docs/development.md](docs/development.md) | Code conventions, tests, data validation, generated files, secrets |
| [docs/architecture.html](docs/architecture.html) | One-page visual overview |
| [results/evaluation_results.md](results/evaluation_results.md) | Every evaluation run and findings |
| [SupportIQ_Project.md](SupportIQ_Project.md) | Project brief, goals and full roadmap |
