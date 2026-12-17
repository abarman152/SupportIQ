# SupportIQ RAG evaluation results

**Setup:** `text-embedding-3-large` · `RecursiveCharacterTextSplitter` · `gpt-5.4-nano` (answer + judge) · Chroma `notebooks/vector_db` · 326 test questions
**Targets (amber / green):** MRR & nDCG 0.75 / 0.90 · coverage 75% / 90% · answer scores 4.0 / 4.5

| Run | Chunk | Overlap | K | MRR | nDCG | Coverage | Accuracy | Completeness | Relevance |
|---|---|---|---|---|---|---|---|---|---|
| 1 ⚠️ | 500 | 200 | 10 | 0.5410 | 0.5819 | 77.7% | 3.57 | 3.13 | 3.89 |
| 2 | 500 | 200 | 5 | 0.5762 | 0.6120 | 74.8% | – | – | – |
| 3 ⚠️ | 1000 | 200 | 5 | 0.5762 | 0.6119 | 74.8% | – | – | – |
| 4 | 1000 | 200 | 10 | 0.6127 | 0.6447 | 82.8% | 3.97 | 3.56 | 4.18 |
| 5 | 1000 | 200 | 15 | 0.6138 | 0.6447 | 84.5% | – | – | – |
| 6 | 1000 | 200 | 20 | 0.6150 | 0.6447 | 86.7% | – | – | – |
| 7 | 1000 | 200 | 30 | 0.6158 | 0.6448 | 87.9% | – | – | – |
| 8 | 1000 | 200 | 25 | 0.6156 | 0.6447 | 87.3% | 4.15 | 3.74 | 4.31 |
| 9 | 2500 | 200 | 25 | **0.6644** | **0.6799** | **88.9%** | **4.26** | **3.86** | **4.34** |

**Bold** = best in column · – = not run

## Findings

- **Best so far: run 9** (2500 / 200, K = 25). Accuracy and relevance pass amber. MRR, nDCG and completeness are still below it.
- **Chunk size matters more than K.** Going from 1000 to 2500 (runs 8 → 9) raised MRR by 0.049. Raising K from 10 to 30 (runs 4 → 7) raised it by 0.003.
- **Higher K mainly adds coverage.** Coverage went from 82.8% to 87.9% as K rose from 10 to 30. nDCG stayed at 0.645.
- **⚠️ Run 1** matches a run on the old MiniLM index (K = 7), so treat it as invalid. **⚠️ Run 3** is identical to run 2, so the 1000-char index likely wasn't loaded. Re-run both if you need them.

## Each new run

1. Set `CHUNK_SIZE` / `CHUNK_OVERLAP` / `RETRIEVAL_K` in `src/supportiq/config.py`, or override them for one run with `SUPPORTIQ_CHUNK_SIZE`, `SUPPORTIQ_CHUNK_OVERLAP` and `SUPPORTIQ_RETRIEVAL_K`.
2. Run `uv run supportiq ingest` if chunking changed, and check the vector count it prints.
3. Run `uv run supportiq eval --retrieval` (and `--answers`), or restart the dashboard. Each run is saved to `results/runs/` with its settings and `index_matches_settings`. Copy the numbers into the table above.

See [docs/evaluation.md](../docs/evaluation.md) for what each metric means.
