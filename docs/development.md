# Development guide

## Setup

```bash
uv sync
```

```bash
cp .env-example .env
```

`uv sync` installs the `supportiq` package in editable mode, so code changes take effect without reinstalling and `import supportiq` works from any folder, notebook or test.

## Where code goes

| You want to… | Put it in |
|---|---|
| Change a path, model, chunk size or K | `src/supportiq/config.py` (nowhere else) |
| Change how documents are loaded or split | `src/supportiq/ingest/` |
| Change retrieval or the prompt | `src/supportiq/rag/` |
| Add a metric | `src/supportiq/evaluation/metrics.py`, as a pure function with a test |
| Add a UI | `src/supportiq/ui/`, plus a subcommand in `cli.py` |
| Try an idea | `notebooks/`, importing from `supportiq` |
| Check or report on data | `scripts/` |

Rules that keep the pipelines consistent:

- **No settings outside `config.py`.** Modules read `config.X` instead of defining their own values.
- **No work at import time.** Create models, clients and stores in `lru_cache` getters (`get_llm`, `get_vectorstore`), so imports stay fast and offline.
- **Notebooks don't define pipeline code.** They import it. Notebooks 01 and 02 are kept as they were for comparison; they use MiniLM and their own scratch index at `notebooks/vector_db`.

## Tests

```bash
uv run pytest
```

The unit tests need no API key and no index. They cover the metric formulas, test-set loading, config paths and chunk sizes. Anything that calls OpenAI (`supportiq eval`) is an integration check you run on purpose.

## Data validation

```bash
python3 scripts/validate_learnhub_corpus.py
```

```bash
python3 scripts/validate_rag_test_v2.py
```

Run them after editing `data/learnhub` or the test set. They use only the standard library and exit with code 1 on errors.

## Generated files

| Path | Made by | In git |
|---|---|---|
| `storage/vector_db/` | `supportiq ingest` | No: rebuild it with `ingest` |
| `notebooks/vector_db/` | notebook 01 | No |
| `results/runs/*.json` | `supportiq eval`, dashboard | Yes: small, and they are the experiment history |

## Secrets

- Keys go in `.env`, which is git-ignored. `.env-example` lists the names with empty values.
- If a push is blocked by GitHub secret scanning, remove the secret from the commit. Don't use the "allow secret" link, and rotate the key if it reached a remote.

## Diagrams

Diagrams in these docs are [Mermaid](https://mermaid.js.org/), which GitHub renders inline. Edit them as text in the same pull request as the code they describe. [architecture.html](architecture.html) is a hand-drawn one-page overview; update it when the pipeline shape changes.
