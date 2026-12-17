# Evaluation

SupportIQ is scored on two separate things: whether **retrieval** finds the right chunks, and whether the **answer** built from them is good. Bad answers usually come from bad retrieval, so check retrieval first.

## Test set

`data/evaluation/rag_test_v2.jsonl`: 326 questions in 18 categories, one JSON object per line.

```json
{"question": "What is the list price of Cloud Engineering Fundamentals (CEF-201)?",
 "keywords": ["CEF-201", "Cloud Engineering Fundamentals", "list price"],
 "reference_answer": "CEF-201 Cloud Engineering Fundamentals has a list price of ₹19,999 for learners in India, including 18% GST.",
 "category": "direct_fact"}
```

| Category | Questions | Category | Questions |
|---|---|---|---|
| direct_fact | 31 | complex | 18 |
| unanswerable | 30 | semantic | 16 |
| paraphrased | 22 | multi_hop | 16 |
| multi_document | 20 | hinglish | 14 |
| keyword_heavy | 19 | comparison | 14 |
| course | 19 | access_control | 14 |
| faculty | 19 | very_complex | 12 |
| syllabus | 19 | ambiguous | 12 |
| batch_schedule | 19 | temporal_version | 12 |

Validate it after editing:

```bash
python3 scripts/validate_rag_test_v2.py
```

## Retrieval metrics

Each question is retrieved with K = 25 chunks. Each keyword is checked for a case-insensitive substring match in each chunk, and each metric is averaged over keywords, then over questions.

```mermaid
flowchart LR
    Q["question"] --> R["25 chunks, ranked"]
    R --> MRR["MRR<br/>1 / rank of first chunk<br/>containing the keyword"]
    R --> ND["nDCG@10<br/>are the matching chunks<br/>near the top of the first 10?"]
    R --> COV["Coverage<br/>% of keywords found<br/>in any of the 25"]
```

| Metric | Formula, per keyword | Reads as | Scope |
|---|---|---|---|
| **MRR** | 1 / rank of the first chunk containing it, 0 if none | 1.0 means it was in chunk 1, 0.5 in chunk 2, 0.33 in chunk 3 | all 25 chunks |
| **nDCG** | DCG of binary hits ÷ DCG of the same hits sorted first | how well hits are ordered within the top 10 | top 10 chunks |
| **Keyword coverage** | keywords found ÷ total keywords × 100 | did retrieval find the facts at all | all 25 chunks |

Things to know when reading them:

- Once K is 10 or more, raising it can raise coverage and MRR (a keyword at rank 20 now counts) but not nDCG, which only looks at the top 10. That's why nDCG stayed at 0.645 for K = 10 to 30.
- nDCG compares against the best ordering of the hits that were retrieved, not against every relevant chunk in the corpus. A question whose keyword never appears scores 0, not a partial score.
- Matching is literal: a chunk that paraphrases a keyword doesn't count.

## Answer metrics (LLM as judge)

For each question, `answer_question` generates an answer exactly as the chat app would. Then `gpt-5.4-nano` compares it with the reference answer and returns structured scores from 1 to 5:

| Score | Question the judge answers |
|---|---|
| **Accuracy** | Is it factually correct compared with the reference? A wrong answer must score 1. |
| **Completeness** | Does it cover all the information in the reference answer? |
| **Relevance** | Does it answer the specific question without extra information? |

The judge also writes `feedback`, shown by `supportiq eval --test N`.

## Targets

Colour thresholds used by the dashboard:

| Metric | Amber | Green |
|---|---|---|
| MRR, nDCG | ≥ 0.75 | ≥ 0.90 |
| Keyword coverage | ≥ 75% | ≥ 90% |
| Accuracy, completeness, relevance | ≥ 4.0 | ≥ 4.5 |

## Experiment loop

```mermaid
flowchart LR
    A["Change a setting<br/>config.py or SUPPORTIQ_* env"] --> B{"Chunking changed?"}
    B -- yes --> C["supportiq ingest<br/>check vector count"]
    B -- no --> D
    C --> D["supportiq eval --retrieval"]
    D --> E{"Retrieval better?"}
    E -- no --> A
    E -- yes --> F["supportiq eval --answers"]
    F --> G["Add a row to<br/>results/evaluation_results.md"]
    G --> A
```

Run the retrieval suite first. It costs one embedding call per question. The answer suite costs two LLM calls per question, so run it only for settings worth keeping.

## Run records

Each suite run writes a JSON file to `results/runs/`, named `<timestamp>_<kind>_c<chunk>-<overlap>_k<K>.json`:

```json
{
  "run_at": "2026-12-17T19:30:00",
  "settings": {"embedding_model": "text-embedding-3-large", "llm_model": "gpt-5.4-nano",
               "judge_model": "gpt-5.4-nano", "chunk_size": 2500, "chunk_overlap": 200,
               "retrieval_k": 25, "ndcg_k": 10},
  "index": {"embedding_model": "text-embedding-3-large", "chunk_size": 2500, "chunk_overlap": 200,
            "documents": 200, "vectors": 409, "dimensions": 3072},
  "index_matches_settings": true,
  "test_set": "data/evaluation/rag_test_v2.jsonl",
  "kind": "retrieval",
  "tests": 326,
  "averages": {"mrr": 0.0, "ndcg": 0.0, "keyword_coverage": 0.0},
  "by_category": {"mrr": {"direct_fact": 0.0}}
}
```

The numbers above are placeholders that show the shape.

If `index_matches_settings` is `false`, the index was built with a different chunk size from the one in `settings`. Re-run `supportiq ingest` and evaluate again. If it is `null`, the index has no manifest.

## Debugging a low score

1. `supportiq eval --test N` shows one question's retrieved-keyword counts, the generated answer and the judge's feedback.
2. In the chat UI, ask the same question and read the **Retrieved Context** panel to see which chunks came back.
3. Use the per-category charts in the dashboard to find weak question types, then check the matching folders in `data/learnhub`.
