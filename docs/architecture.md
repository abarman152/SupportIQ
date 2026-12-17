# Architecture

SupportIQ has three pipelines that share one vector store and one config file:

- **Indexing** writes the vector store.
- **Answering** reads it to answer questions.
- **Evaluation** runs the answering code against a fixed test set and records the scores.

## 1. System overview

```mermaid
flowchart TB
    subgraph IDX["Indexing"]
        direction LR
        KB[("data/learnhub<br/>200 .md")] --> LD["loader.fetch_documents"] --> CH["chunker.create_chunks"] --> IX["indexer.create_embeddings"]
    end

    VDB[("storage/vector_db<br/>Chroma · 409 × 3072")]
    MAN[/"supportiq_index.json<br/>manifest"/]

    subgraph ANS["Answering"]
        direction LR
        RT["retriever.fetch_context"] --> AN["answer.answer_question"]
    end

    subgraph EVL["Evaluation"]
        direction LR
        DS["dataset.load_tests"] --> RN["runner"] --> MT["metrics"]
        RN --> JG["judge"]
    end

    IX -- "writes vectors" --> VDB
    IX -- "records settings" --> MAN
    RT -- "similarity search" --> VDB
    RN -- "calls" --> RT
    RN -- "calls" --> AN
    RN -- "reads" --> MAN
    RN -- "saves" --> RUNS[("results/runs/*.json")]
```

Every box reads its settings from `config.py`, and four of them call the OpenAI API: the indexer and retriever for embeddings, the answerer and judge for chat completions. Those links are left out to keep the picture readable.

## 2. Indexing pipeline

`supportiq ingest` → `supportiq.ingest.indexer.run_ingest`

```mermaid
flowchart LR
    A[("data/learnhub/*/**.md")] -->|"DirectoryLoader<br/>utf-8"| B["200 Documents<br/>metadata: source, doc_type"]
    B -->|"RecursiveCharacterTextSplitter<br/>2500 / 200"| C["409 chunks"]
    C -->|"text-embedding-3-large"| D["409 vectors × 3072"]
    D -->|"delete old collection,<br/>then from_documents"| E[("storage/vector_db")]
    E --> F[/"supportiq_index.json"/]
```

| Step | Module | Details |
|---|---|---|
| Load | `ingest/loader.py` | One loader per top-level folder. The folder name becomes `doc_type` (e.g. `refunds`, `courses`). |
| Chunk | `ingest/chunker.py` | Splits on paragraphs, then lines, then words, so chunks break at natural boundaries. |
| Embed + store | `ingest/indexer.py` | Deletes the existing collection first, so the index never mixes settings. |
| Manifest | `ingest/indexer.py` | Saves `chunk_size`, `chunk_overlap`, model, document and vector counts next to the index. |

Ingest always rebuilds from scratch. Re-run it whenever chunking settings or documents change.

## 3. Answering one question

`supportiq chat` → `supportiq.ui.chat_app` → `supportiq.rag.answer.answer_question`

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant UI as chat_app (Gradio)
    participant AN as answer.py
    participant RT as retriever.py
    participant DB as Chroma
    participant OAI as OpenAI

    U->>UI: question
    UI->>AN: answer_question(question, history)
    AN->>AN: combined_question: earlier user turns + question
    AN->>RT: fetch_context(combined)
    RT->>OAI: embed query (text-embedding-3-large)
    OAI-->>RT: 3072-dim vector
    RT->>DB: similarity search, k = 25
    DB-->>RT: 25 chunks
    RT-->>AN: chunks
    AN->>AN: SYSTEM_PROMPT with chunks as context, plus chat history
    AN->>OAI: chat completion (gpt-5.4-nano)
    OAI-->>AN: answer
    AN-->>UI: answer + chunks
    UI-->>U: answer, with sources in the side panel
```

Retrieval uses all earlier **user** messages plus the new question, so follow-ups like "and the fee for that?" still find the right chunks. The LLM receives the full chat history.

## 4. Evaluation flow

`supportiq eval` / `supportiq dashboard` → `supportiq.evaluation.runner`

```mermaid
flowchart LR
    T[("rag_test_v2.jsonl<br/>326 questions")] --> R{runner}
    R -->|"retrieval suite"| F["fetch_context"] --> M["metrics.score_retrieval<br/>MRR · nDCG@10 · coverage"]
    R -->|"answer suite"| A["answer_question"] --> J["judge.judge_answer<br/>gpt-5.4-nano via litellm"]
    M --> AGG["averages +<br/>per-category"]
    J --> AGG
    AGG --> REC[("results/runs/<br/>timestamp_kind_c2500-200_k25.json")]
    AGG --> UI["dashboard cards + charts<br/>or terminal output"]
```

Evaluation calls the same `fetch_context` and `answer_question` as the chat app, so it measures exactly what users get. See [evaluation.md](evaluation.md) for the metrics.

## 5. Module dependencies

Arrows point from a module to what it imports. Every module also imports `config`, which isn't drawn. Nothing imports the UI or CLI, so the core can be reused by an API or batch job later.

```mermaid
flowchart TB
    cli["cli.py"] --> chat["ui/chat_app"]
    cli --> dash["ui/eval_dashboard"]
    cli --> runner
    cli --> indexer

    chat --> answer["rag/answer"]
    dash --> runner["evaluation/runner"]

    runner --> dataset["evaluation/dataset"]
    runner --> metrics["evaluation/metrics"]
    runner --> judge["evaluation/judge"]
    runner --> answer
    runner --> retriever
    runner --> indexer

    answer --> retriever["rag/retriever"]
    answer --> prompts["rag/prompts"]
    retriever --> emb["embeddings"]
    indexer["ingest/indexer"] --> loader["ingest/loader"]
    indexer --> chunker["ingest/chunker"]
    indexer --> emb

```

`metrics.py` imports nothing from the project, so it is tested without network access or an index.

## 6. Data models

```mermaid
classDiagram
    class TestQuestion {
        str question
        list~str~ keywords
        str reference_answer
        str category
    }
    class RetrievalEval {
        float mrr
        float ndcg
        int keywords_found
        int total_keywords
        float keyword_coverage
    }
    class AnswerEval {
        str feedback
        float accuracy
        float completeness
        float relevance
    }
    class RunRecord {
        str run_at
        str kind
        dict settings
        dict index
        bool index_matches_settings
        int tests
        dict averages
        dict by_category
    }
    TestQuestion ..> RetrievalEval : metrics.score_retrieval
    TestQuestion ..> AnswerEval : judge.judge_answer
    RetrievalEval ..> RunRecord : averaged
    AnswerEval ..> RunRecord : averaged
```

`TestQuestion`, `RetrievalEval` and `AnswerEval` are Pydantic models. `AnswerEval` doubles as the JSON schema the judge must answer in. `RunRecord` is the JSON written to `results/runs/`.

## 7. Design decisions

| Decision | Why |
|---|---|
| One `config.py` | The vector store path and embedding model were once defined in two files that drifted apart. Now there's one definition. |
| Index manifest | Records how the index was built, so a run against a stale index is flagged (`index_matches_settings: false`) instead of silently mislabelled. |
| Lazy model and store creation (`lru_cache`) | Importing the package makes no network calls and needs no API key, so tests and `--help` run offline. |
| Evaluation reuses the live code | Scores reflect what users actually get, not a separate copy of the pipeline. |
| Notebooks keep their own scratch index | Exploration with other models (MiniLM) can't overwrite the production index. |
| `src/` layout, installed with `uv sync` | Imports work from any folder, and the local `evaluation` package can't be confused with a PyPI package of the same name. |
