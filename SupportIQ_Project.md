# SupportIQ — Production RAG Knowledge Copilot

**Tagline:** Cited, verifiable answers for customer support, with an evaluation gate that blocks any change that makes answers worse.

Project 1 of the AI Engineer portfolio (Bengaluru 2026 market study, 26–27 Sep 2026).

---

## Contents

1. [Project description](#1-project-description)
2. [Industry problem it solves](#2-industry-problem-it-solves)
3. [Why this domain for a job-ready resume](#3-why-this-domain-for-a-job-ready-resume)
4. [Who uses it](#4-who-uses-it)
5. [How it works](#5-how-it-works)
6. [Vector database: yes, PostgreSQL + pgvector](#6-vector-database-yes-postgresql--pgvector)
7. [Features](#7-features)
8. [Evaluation gate](#8-evaluation-gate)
9. [Architecture](#9-architecture)
10. [Tech stack](#10-tech-stack)
11. [Repository structure](#11-repository-structure)
12. [Testing](#12-testing)
13. [Deployment](#13-deployment)
14. [Scope by phase](#14-scope-by-phase)
15. [What to measure](#15-what-to-measure)
16. [README contents](#16-readme-contents)
17. [Build plan: days 1–30](#17-build-plan-days-130)
18. [Resume, GitHub and LinkedIn text](#18-resume-github-and-linkedin-text)
19. [Interview questions it prepares you for](#19-interview-questions-it-prepares-you-for)
20. [Other applications of the same platform](#20-other-applications-of-the-same-platform)
21. [Market evidence behind this project](#21-market-evidence-behind-this-project)
22. [Done checklist](#22-done-checklist)

---

## 1. Project description

SupportIQ is a knowledge copilot for the support team of **LearnHub**, a fictional online-learning platform. It answers questions from students and support agents using the company's own help-centre articles, policies and course FAQs. Every answer cites its source. When the documents don't cover a question, the system says so and escalates instead of guessing.

The model is the easy part. The project focuses on what makes a RAG system trustworthy in production:

- **Retrieval:** hybrid keyword + vector search on PostgreSQL/pgvector, with reranking.
- **Refusal:** no answer when the evidence is weak.
- **Access control:** internal-only notes never reach students.
- **Tracing:** every request records its steps, latency and cost.
- **Evaluation gate:** a versioned test set runs in CI on every pull request and blocks changes that lower accuracy.

**RAG in one line:** before the language model answers, the system searches your documents and hands the most relevant passages to the model, so the answer comes from your content instead of the model's memory.

---

## 2. Industry problem it solves

In most companies the answers people need are buried in documents: policies, manuals, course material, contracts, support articles. People search by keyword (and miss anything phrased differently), ask a colleague (slow), or ask a chatbot (which can make things up).

SupportIQ answers **only from the company's own documents**, **cites the exact source**, and **says "I don't know" when the documents don't cover it**. The evaluation gate proves answers stay accurate as the system changes, which is what makes a company willing to trust it.

### The specific problem (LearnHub support)

Online-learning platforms get a steady stream of repetitive queries about refunds, batch schedules, payment failures, certificates, exam rules and app issues.

- Agents search dozens of articles per ticket.
- New agents take weeks to learn the policies.
- Answers vary from agent to agent.
- Generic chatbots invent policy details, can't show where an answer came from, and nobody can tell whether a change made them better or worse.

### The same problem in other industries

| Industry | Problem today | What the system does |
|---|---|---|
| **EdTech** | Students' doubts and support questions pile up; tutors and agents repeat themselves | Answers from course content and help articles with citations; escalates what it can't answer |
| **Customer support / SaaS** | Agents search many articles per ticket; onboarding is slow | Suggests a cited reply instantly; fewer escalations |
| **Banking / fintech / insurance** | Staff must follow regulatory circulars and internal policies exactly; wrong answers carry compliance risk | Answers only from approved policy text, cites the clause, refuses when unsure |
| **Legal** | Lawyers read long contracts and judgments to find one clause | Finds and quotes the relevant clause |
| **Healthcare / pharma** | Guidelines and drug documents are long and change often | Cited lookups from current guidelines; old versions stay traceable |
| **HR / internal IT** | Employees keep asking about leave, reimbursements, VPN setup | Self-service answers from handbooks |
| **Manufacturing** | Technicians need the right step from equipment manuals | Cited answers from manuals and SOPs |

---

## 3. Why this domain for a job-ready resume

**Decision: build it as a customer-support knowledge copilot for an EdTech platform.**

1. **It matches the early-career postings in the research.** Support automation came up repeatedly:

   | Company | Role | What the posting asks for |
   |---|---|---|
   | Observe.AI | AI Agent Engineer (1 yr) | RAG, LLMs, workflow building |
   | Composio | Applied AI Engineer (2 yrs) | Support agents, eval suites, human-in-the-loop |
   | ServiceNow (Moveworks) | AI Agent Engineer | Support/IT agents |
   | DevRev | Forward Deployed Engineer | AI for support workflows |
   | Glean | SWE Agents / Evals | Enterprise knowledge + evaluation |

   Product and SaaS company postings mention agents in 90% and evaluation in 51%.

2. **It connects your projects into one story.** SupportIQ becomes the search tool that Project 2 (the support agent) uses. In interviews: *"I built the support AI stack end to end: retrieval, an agent that takes approved actions, and the evaluation that proves both work."*

3. **You have domain credibility.** You work at Infinity Learn, so the EdTech support problem comes from experience, not a tutorial.

4. **The data is safe and yours.** You write the help-centre articles and policies yourself (synthetic but realistic). There are no privacy or copyright issues, and you control the golden set.

5. **Recruiters understand the results.** Beyond recall and faithfulness, you report answer rate with citations, correct escalations, and time and cost per answer.

### Why not the other options (for now)

- **Banking/compliance assistant:** good for BFSI roles (RAG appears in 41% of BFSI postings), but it needs real regulatory documents whose reuse terms you'd have to check, and it doesn't connect to your other projects. Add it later as a second corpus to show the platform generalizes.
- **Enterprise search:** too generic; every student builds "chat with your PDFs."
- **Pure student doubt-solver:** reads like a study-help app rather than an enterprise system.

### What makes it stand out, whatever the domain

1. A **live demo link** at the top of the README.
2. A **dated results table** produced by your eval script.
3. A **visible CI gate**: a pull request blocked because quality dropped.

Most candidates' RAG projects show none of these.

---

## 4. Who uses it

| User | How they use it |
|---|---|
| **Students** | Self-service answers in the help widget; escalated to a human when the system isn't sure |
| **Support agents** | A suggested cited reply for each ticket, including internal-only notes students never see |
| **Support leads** | See which questions go unanswered, which shows gaps in the documentation |
| **Engineers** | Change prompts, models or retrieval settings safely, because the eval gate catches regressions |

Example:

> **Student:** "What's the refund window for a cancelled course?"
> **SupportIQ:** "You can request a refund within 7 days of purchase. [Refund Policy, §3]"
> If no document covers the question: "I don't have that information. I've passed your question to our support team."

---

## 5. How it works

Every question passes through these steps:

1. **Ingestion (once per document).** The system reads each document and splits it into chunks of a few paragraphs, keeping section headings. For each chunk it stores the text and an **embedding**: a list of numbers that represents meaning, so similar meanings get similar numbers.
2. **Retrieval (every question).** Two searches run at once:
   - **Keyword search (BM25)** finds exact terms like "refund", "EMI" or "Section 4.2".
   - **Vector search** finds paraphrases, so "get my money back" matches a refund passage.

   **Reciprocal Rank Fusion (RRF)** merges the two ranked lists. A **reranker** re-scores the top ~20 passages and keeps the best 5.
3. **Generation.** The model receives the question and those passages, answers with citations, and refuses when the evidence is weak.
4. **Verification.** A grounding check confirms the answer is supported by the passages before it's returned.
5. **Storage.** PostgreSQL holds documents, chunks, vectors and logs.
6. **Cache and limits.** Redis stores answers to repeated questions and limits requests per user.
7. **Observability.** Each request records step timings, tokens and cost, so a wrong answer can be traced to either retrieval or generation.

---

## 6. Vector database: yes, PostgreSQL + pgvector

The pgvector extension turns PostgreSQL into a vector database. It stores each chunk's embedding and finds the chunks closest in meaning to the question, using an HNSW index for speed.

SupportIQ uses **hybrid retrieval**, two methods side by side:

- **pgvector (meaning):** matches paraphrases.
- **Postgres full-text search (BM25-style keywords):** catches exact terms vectors often miss, such as policy numbers and product codes.

### Why pgvector and not a dedicated vector database

| Option | Strengths | Weaknesses |
|---|---|---|
| **pgvector (chosen)** | One database for documents, vectors, logs and users; SQL filters (category, audience, version); cheap; most companies already run Postgres | Slower than dedicated engines at very large scale (tens of millions of vectors and above) |
| **Qdrant / Weaviate / Milvus** | Built for vectors; fast filtering at scale; built-in hybrid search | A second system to run and keep in sync |
| **Pinecone** | Fully managed; scales easily | Paid; data leaves your infrastructure |
| **FAISS / Chroma** | Easy for prototypes | FAISS is a library, not a database; Chroma is mainly for demos |

**Interview answer:** "I chose pgvector because one database is simpler to run and supports metadata filters in SQL. I'd move to Qdrant or Milvus when vectors pass tens of millions or retrieval latency misses the target. Retrieval sits behind an interface, so swapping it is one module."

Make that true in code: a `VectorStore` interface with a `PgVectorStore` implementation, so a `QdrantStore` can be added later.

---

## 7. Features

### 7.1 Question answering
- **Cited answers:** every claim links to the exact article and section.
- **Refusal and escalation:** below a confidence threshold, the system says it doesn't have the information and creates an escalation record.
- **Two answer modes:** short customer-friendly replies for students; detailed replies with internal notes for agents.
- **Streaming responses** so the answer appears as it's generated.

### 7.2 Retrieval
- **Hybrid search:** keyword (Postgres full-text) + vector (pgvector).
- **Rank fusion (RRF)** plus a **cross-encoder reranker**.
- **Metadata filters:** category (payments, exams, certificates), audience (student/agent), document version.
- **Swappable vector store** behind a `VectorStore` interface.

### 7.3 Knowledge management
- **Ingestion API** for Markdown, HTML and PDF.
- **Structure-aware chunking:** split by headings, keep section titles, overlap chunks so answers aren't cut in half.
- **Idempotent re-ingestion:** unchanged documents are skipped by content hash; changed ones are re-indexed and old chunks retired.
- **Document versioning:** answers record which version they used.
- **Access control:** chunks tagged `public` or `internal`; students never retrieve internal content.

### 7.4 Answer quality and safety
- **Grounding check** before an answer is returned.
- **Prompt-injection defence:** retrieved text is treated as data; instructions hidden in documents are ignored and flagged.
- **PII masking** of phone numbers, emails and payment references in logs.
- **Strict templates** for sensitive categories (refunds, exam disputes) that must quote policy text exactly.

### 7.5 Evaluation and quality gate (core differentiator)
- **Versioned golden set** with unanswerable and Hinglish questions.
- **Automated metrics** for retrieval, answer quality, refusal, latency and cost.
- **Calibrated LLM judge.**
- **CI gate** that comments results on each pull request and fails it on regressions.
- **Ablation reports.**

Details in [Section 8](#8-evaluation-gate).

### 7.6 Production and operations
- **FastAPI service** with typed request/response models and OpenAPI docs.
- **Redis:** answer cache keyed by question + index version (so it resets when documents change) and per-user rate limiting.
- **Tracing:** OpenTelemetry spans for retrieve, rerank, generate and verify; tokens and cost per request; viewable in Langfuse.
- **Resilience:** timeouts, retries, and fallback to a second model (e.g., local Ollama) if the main provider fails.
- **Configuration:** typed settings from environment variables; `.env.example` committed, secrets never committed.
- **Deployment:** Docker Compose locally; public demo with a spend cap and rate limits.

### 7.7 Support-lead insights
- **Unanswered-questions report:** the most frequent refused or escalated questions, showing which help articles are missing.
- **Feedback capture:** thumbs up/down on answers, stored as candidates for the golden set.

### 7.8 Developer experience
- `make up`, `make test`, `make eval`: three commands from clone to results.
- Unit, integration and contract tests.
- ruff, mypy, pre-commit hooks; `uv.lock` for reproducible installs.
- Architecture diagram, decision records, and a README with results and known limitations.

---

## 8. Evaluation gate

### Golden set
- 100–150 realistic support questions, each with the expected source passage.
- About 15% deliberately unanswerable, to test refusal.
- A subset phrased in Hinglish, the way Indian users write.
- Stored as `evals/datasets/golden_v1.jsonl` and versioned in Git.

### Metrics

| Metric | What it tells you |
|---|---|
| **recall@5** | Did the correct passage appear in the top 5 results? |
| **MRR** | How high up the list was the correct passage? |
| **Faithfulness** | Is every claim in the answer supported by the retrieved passages? |
| **Answer correctness** | Does the answer match the expected answer? |
| **Refusal accuracy** | Does it refuse only the unanswerable questions? |
| **Internal-document leakage** | Internal content shown to students (must be 0) |
| **p50 / p95 latency** | Typical and slow-tail response time |
| **Cost per 1,000 queries** | What running it costs |

### Judge calibration
Faithfulness is scored by a second model acting as judge. Before trusting it, compare its scores with 30 answers you labelled by hand and report the agreement.

### CI gate
GitHub Actions runs the eval script on every pull request, posts the results table as a PR comment, and fails the PR if recall@5, faithfulness or refusal accuracy drops beyond a set tolerance.

### Ablations (committed results tables)
- Chunk size (e.g., 300 vs 600 vs 1,000 tokens)
- Keyword only vs vector only vs hybrid
- With and without the reranker
- Hosted model vs local model (quality, latency, cost)

---

## 9. Architecture

```text
                ┌──────────────┐
                │ Web UI / API │  (help widget + agent console; OpenAPI docs)
                └──────┬───────┘
                ┌──────▼───────┐      ┌─────────────────┐
                │   FastAPI    │─────▶│ Redis: cache +  │
                │  /ask /ingest│      │ rate limits     │
                └──────┬───────┘      └─────────────────┘
        ┌──────────────┼───────────────────┐
  ┌─────▼──────┐ ┌─────▼──────┐     ┌──────▼───────┐
  │ Ingestion  │ │ Retriever  │     │  Generator   │
  │ parse,chunk│ │ BM25+dense │────▶│ LLM + cite + │
  │ embed      │ │ RRF,rerank │     │ verify/refuse│
  └─────┬──────┘ └─────┬──────┘     └──────┬───────┘
        └───────┬──────┘                   │
         ┌──────▼─────────────┐    ┌───────▼────────┐
         │ Postgres + pgvector│    │ OpenTelemetry/ │
         │ docs, chunks, runs │    │ Langfuse traces│
         └────────────────────┘    └────────────────┘

  CI: pytest → evals/run.py on golden set → fail PR if recall@5 or faithfulness drops
```

| Component | Role and design choice |
|---|---|
| Ingestion | Parses documents, chunks by structure with overlap, stores metadata and embeddings; idempotent by content hash |
| Retriever | Hybrid BM25 + vector search, RRF fusion, cross-encoder reranking, audience/category filters |
| Generator | Prompt with retrieved chunks, inline citations, refusal when evidence is weak, grounding check |
| Postgres + pgvector | One datastore for documents, chunks, vectors and run logs |
| Redis | Response cache (keyed by query + index version) and per-user rate limits |
| Evaluation | Golden set, metrics, calibrated judge, CI gate, ablations |
| Observability | Trace per request, token and cost accounting, error rates |

---

## 10. Tech stack

| Layer | Choice |
|---|---|
| Language | Python 3.12 |
| API | FastAPI, Pydantic v2 |
| Database / vectors | PostgreSQL 16 + pgvector (HNSW index); Postgres full-text search for keywords |
| Cache / limits | Redis |
| Embeddings | sentence-transformer model or a hosted embedding API |
| Reranker | cross-encoder |
| LLMs | one hosted model + Ollama local model as fallback and for comparison |
| Observability | OpenTelemetry + Langfuse (self-hosted) |
| Quality | pytest, ruff, mypy, pre-commit, uv |
| Packaging | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Hosting | AWS App Runner or ECS Fargate, or Render for the demo |

---

## 11. Repository structure

```text
supportiq/
├── README.md
├── pyproject.toml  uv.lock
├── src/supportiq/
│   ├── api/            # routers, schemas, dependencies
│   ├── ingestion/      # loaders, chunkers, embedder
│   ├── retrieval/      # bm25, dense, fusion, reranker, VectorStore interface
│   ├── generation/     # prompts, llm client, citations, refusal, grounding check
│   ├── access/         # audience filtering (public vs internal)
│   ├── storage/        # SQLAlchemy models, pgvector queries, migrations
│   ├── cache/          # redis cache, rate limiter
│   ├── observability/  # tracing, cost accounting
│   └── settings.py     # pydantic-settings
├── data/
│   └── learnhub/       # synthetic help-centre articles and policies (yours)
├── evals/
│   ├── datasets/golden_v1.jsonl
│   ├── metrics.py  run.py  judge_calibration.py
│   └── results/        # dated result tables (committed)
├── tests/
│   ├── unit/           # chunker, fusion, citation parser, refusal
│   └── integration/    # API + Postgres via docker compose
├── configs/            # dev.yaml, prod.yaml
├── scripts/            # ingest_corpus.py, load_test.py
├── docs/               # architecture.md, adr/0001-pgvector.md
├── Dockerfile  docker-compose.yml  .env.example  Makefile
└── .github/workflows/  # ci.yml, eval.yml
```

---

## 12. Testing

| Type | What it checks |
|---|---|
| **Unit** | Chunk boundaries, RRF fusion order, citation parsing, refusal threshold, PII masking |
| **Integration** | `/ingest` then `/ask` against a fixed mini-corpus in a real Postgres (Docker in CI) |
| **Access control** | A student request never returns internal chunks |
| **Contract** | OpenAPI schema snapshot, to catch accidental API changes |
| **Regression** | The eval workflow fails the PR when recall@5 or faithfulness drops beyond tolerance |

---

## 13. Deployment

- Docker image deployed to AWS App Runner or ECS Fargate (or the Render free tier).
- Managed Postgres with pgvector; Redis.
- Secrets from the platform's secret store, never in the repo.
- Spend cap and rate limits on the public demo.
- Synthetic LearnHub data only; no real customer data.

---

## 14. Scope by phase

| Phase | Included |
|---|---|
| **v1 — Weeks 1–4 (must ship)** | Ingestion, hybrid retrieval, reranker, cited answers, refusal, access control, golden set + metrics, CI eval gate, tracing, cache, rate limits, Docker, public demo, README |
| **v1.1 — Stretch** | Hinglish subset, feedback capture, unanswered-questions report, second corpus (public banking policy documents) to show the platform generalizes |
| **Later — used by Project 2** | Exposed as a tool (MCP server) for the support agent |

**Non-goals:** training models, multi-tenant billing, real customer data.

---

## 15. What to measure

These are targets to track, not results to claim. Report only what your eval script produces.

- Retrieval recall@5 and MRR on the golden set
- Faithfulness and answer correctness
- Refusal accuracy on unanswerable questions
- Internal-document leakage (must be 0)
- p50/p95 latency and cost per 1,000 queries
- Cache hit rate on repeated questions

---

## 16. README contents

1. **Problem:** who has it, what goes in and out
2. **Why it matters:** the support problem in one paragraph
3. **Architecture:** Mermaid diagram + component list
4. **Demo:** live URL, 60-second GIF, sample questions
5. **Features:** described as capabilities, not libraries
6. **Tech stack:** with the reason for each choice
7. **System design:** data flow, scaling limits, failure handling
8. **Setup:** `git clone`, `make up`, `make test`
9. **API documentation:** link to OpenAPI docs, example calls
10. **Evaluation:** dataset, metric definitions, dated results table
11. **Benchmarks:** ablation tables
12. **Performance:** p50/p95 latency, test environment
13. **Cost:** cost per 1,000 queries, budget controls
14. **Limitations:** known failure cases, what didn't work
15. **Security considerations:** secrets, PII, prompt injection, access control
16. **Future improvements:** three concrete next steps

---

## 17. Build plan: days 1–30

| Week | Goal | Build | GitHub milestone | Testing | Deployment | Documentation |
|---|---|---|---|---|---|---|
| 1 (days 1–7) | Foundation | Repo template (uv, ruff, mypy, pytest, pre-commit), Docker Compose (API + Postgres/pgvector + Redis), typed settings; write the LearnHub help-centre corpus | Public repo; CI running lint + tests | Config and health tests | Compose runs locally | README skeleton, architecture sketch |
| 2 (days 8–14) | Ingestion + retrieval | Loaders, structure-aware chunking, embeddings, keyword + vector search, RRF, access tags | v0.1: `/ingest`, `/search` | Chunker, fusion and access-filter unit tests | — | ADR: why pgvector |
| 3 (days 15–21) | Answers + evaluation | Cited answers, refusal, grounding check, reranker; golden set v1; metrics runner; judge calibration | v0.2: `/ask`, `evals/results/` | Integration test `/ingest` → `/ask` on a mini-corpus | — | First results table + ablations |
| 4 (days 22–30) | Production pass | Tracing + cost accounting, Redis cache + rate limits, fallback model, eval workflow gating PRs | v1.0 release | Eval gate in CI; load smoke test | Public demo with spend cap | Full README (16 sections), demo GIF |

---

## 18. Resume, GitHub and LinkedIn text

### Resume entry

**SupportIQ — Production RAG Knowledge Copilot** *(Python, FastAPI, PostgreSQL/pgvector, Redis, Docker, GitHub Actions)*

- Built a support knowledge copilot that answers customer and agent queries from [N] help-centre and policy documents with cited sources, using hybrid BM25 + vector search and reranking.
- Designed a [N]-question golden set including unanswerable cases; automated recall@5, faithfulness and refusal-accuracy checks in CI that block regressions.
- Added per-request tracing, caching and rate limiting; measured p95 latency of [X] s and cost of ₹[Y] per 1,000 queries.
- Deployed publicly on [AWS/Render] with a live demo and reproducible evaluation results.

Replace every [N], [X] and [Y] only with numbers your own runs produced. Never estimate.

### One-liner
SupportIQ — a production RAG knowledge copilot with hybrid search, cited answers and a CI evaluation gate.

### GitHub repo description (under 350 characters)
Production-oriented RAG copilot for customer support: hybrid BM25 + pgvector retrieval, reranking, cited answers, refusal, role-based access, tracing, and an evaluation gate that blocks regressions in CI. FastAPI · PostgreSQL · Redis · Docker.

### LinkedIn / portfolio (about 60 words)
SupportIQ answers support questions from an online-learning platform's help centre with cited sources, and escalates when it isn't sure. I built hybrid retrieval on PostgreSQL/pgvector, a grounding check, role-based access, tracing and cost tracking. A versioned test set runs on every pull request and blocks changes that reduce accuracy. Live demo and reproducible results in the repo.

### Interview summary
"A retrieval platform that answers questions from an organization's own documents with citations and refusals, using hybrid search on PostgreSQL/pgvector, with an automated evaluation gate that blocks any change that lowers answer accuracy. I demonstrated it on EdTech support content, and the same platform applies to compliance and enterprise search."

---

## 19. Interview questions it prepares you for

### Architecture
- Why pgvector instead of a dedicated vector database? When would you switch?
- How does the cache stay correct when documents are re-ingested?
- How would this scale to 10 million chunks or 100 requests per second?
- How do you enforce that students never see internal documents?

### AI
- Why hybrid retrieval and RRF? What did your ablation show?
- How do you measure faithfulness, and how did you validate the LLM judge?
- How did you choose chunk size and the embedding model?
- When would you fine-tune a model instead of using RAG?
- How do you detect and handle hallucinations?

### Production
- What happens when the LLM provider times out?
- How do you control cost on a public demo?
- Which traces helped you debug a bad answer?
- How would you roll out a new model or prompt safely?

---

## 20. Other applications of the same platform

Changing only the documents and the golden set gives you:

1. **Student doubt-solver:** cited answers from textbooks, around the clock
2. **Support agent copilot:** a suggested cited reply per ticket, approved by the agent
3. **Customer-facing help bot:** answers from the help centre, hands off to a human when unsure
4. **Compliance assistant:** "Is this allowed under our policy?" with the clause quoted
5. **Enterprise search:** one search box across wikis, PDFs and manuals, respecting permissions
6. **Onboarding assistant:** new employees ask about processes, tools and rules
7. **Contract and document Q&A:** for legal and procurement teams
8. **Knowledge tool for other AI systems:** Project 2's agent calls SupportIQ as its search tool

---

## 21. Market evidence behind this project

From the Bengaluru AI Engineer market study (372 India AI/ML postings, collected 26–27 Sep 2026; 60 early-career GitHub repositories):

- **RAG** appears in **50%** of AI/GenAI Engineer postings, **30%** of the company-balanced sample, and **59%** of an independent India dataset (AI Engineering Field Guide, Feb–Aug 2026). It is 41% in BFSI postings.
- **Evaluation** is named in **39%** of balanced postings and **49%** of AI-focused software engineering postings.
- **Monitoring/observability** appears in **54%** of postings but only **10%** of early-career repos have metrics or tracing code.
- **CI/CD:** 31% of postings vs 17% of repos. **Hosted deployment:** 55% vs 30%.
- RAG is the most common architecture in early-career repos, so a basic version doesn't differentiate. The evaluation gate, hybrid retrieval, refusal, access control and observability do.

Sources: company careers systems (full URLs in `data/jobs.csv` of the research bundle); AI Engineering Field Guide (github.com/alexeygrigorev/ai-engineering-field-guide); Naukri JobSpeak Aug 2026 via ANI.

---

## 22. Done checklist

- [ ] Public repo with a clear README and architecture diagram
- [ ] `make up`, `make test`, `make eval` work from a fresh clone
- [ ] Hybrid retrieval + reranker + cited answers + refusal
- [ ] Access control verified by tests (zero internal leakage)
- [ ] Golden set (100+ questions, ~15% unanswerable) committed and versioned
- [ ] Judge calibrated against hand labels; agreement reported
- [ ] CI eval gate blocks a deliberately degraded pull request (keep that PR visible)
- [ ] Tracing with latency and cost per request
- [ ] Live demo with spend cap and rate limits
- [ ] Dated results table and ablation tables in the README
- [ ] Limitations and security sections written
- [ ] Resume bullets filled with your measured numbers only
