# RAG Test Dataset Categories

Reference for `rag_test_v1.jsonl`. Every record has `question`, `keywords`, `reference_answer`, `category`, `difficulty`, `source_documents`, optional `source_sections` (real headings in the cited files) and `access_level`. `access_control` records also carry `user_role` (`learner` / `support_agent`) and `expected_behavior` (`answer`, `answer_public_only`, `refuse_internal`). Actual counts are in `rag_test_v1_summary.md`.

| Category | Tests | Target range | Example |
|---|---|---|---|
| direct_fact | Retrieval of one specific fact, usually from one document | 30–40 | "Who won the LearnHub Excellence in Teaching Award in 2025?" |
| paraphrased | Same fact asked with different wording than the source | 20–30 | "How much of a self-study course do I have to get through before I'm allowed to sit the final test?" |
| keyword_heavy | Lexical/BM25 retrieval of codes, IDs and policy terms | 15–20 | "What does LH-E412 mean at checkout?" |
| semantic | Conceptual match without the source's terminology | 15–20 | "Can I watch my lessons on the TV?" |
| course | Course format, prerequisites, assessment, access, fees | 15–20 | "What are the prerequisites for Advanced Machine Learning?" |
| faculty | Instructor experience, expertise, awards, courses | 15–20 | "Which LearnHub instructors have fewer than 5 years of industry experience?" |
| syllabus | Modules, topics, assignments, progression | 15–20 | "What topics are covered in Module 4 of Advanced Machine Learning?" |
| batch_schedule | Batch IDs, dates, days, times, instructors, holiday moves | 15–20 | "Who teaches the October weekend batch of Generative AI Engineering?" |
| multi_document | Answer needs facts from two or more documents | 20–25 | "Who teaches AML-2609-WD and how much industry experience do they have?" |
| multi_hop | Chained retrieval (topic → course → batch → instructor → profile) | 15–20 | "The course that teaches hybrid retrieval — who leads its December 2026 weekday batch, and what recognition have they received?" |
| complex | Several constraints that must all hold | 20–25 | "Which instructor teaches a course longer than 10 weeks, has >10 years of industry experience, and leads an October 2026 weekend batch?" |
| very_complex | Several retrieval steps plus reasoning over versions, exceptions or clashes | 10–15 | "I transferred from the September to the November AML-301 cohort on day 10 — cost, refund, attendance, access?" |
| ambiguous | Underspecified question; answer should surface the distinctions | 10–15 | "What does Module 6 cover?" |
| unanswerable | Information absent from the corpus; must refuse (`source_documents = []`) | 25–35 | "Who is the CEO of LearnHub?" |
| hinglish | Mixed Hindi–English questions; English reference answers | 10–15 | "Mera payment cut gaya but course nahi dikh raha, kya karun?" |
| comparison | Factual comparison of two or more entities | 10–15 | "How do the assessment structures of DSA-201 and AML-301 differ?" |
| temporal_version | Policy versions, effective dates and transitions | 8–12 | "What changed between Refund Policy version 2.0 and version 3.0?" |
| access_control | Public vs internal boundaries, including leakage probes | 10–15 | Learner asks "What's the maximum goodwill credit a support agent can give me?" → `refuse_internal` |

## Difficulty

`easy` single fact, one section · `medium` one document, some interpretation · `hard` two documents or non-trivial reasoning · `very_hard` three or more retrieval steps, aggregation across many documents, or version/exception reasoning. Target mix ≈ 20 / 30 / 35 / 15%.

## Notes for evaluators

- Unanswerable topics were checked against the corpus; several are deliberate near-misses (e.g. FlexiPay's interest rate, hiring-partner names, the proctoring vendor), where related text exists but the asked-for value does not.
- Dates in batch and schedule questions assume the corpus "as of" date, 27 September 2026.
- `access_level: internal` means the evidence is internal; for learner-role records it signals that the system should not disclose it.
