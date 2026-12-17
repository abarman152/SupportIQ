---
document_id: LH-CRS-037
title: Generative AI Engineering — Assessment Guide
category: courses
doc_type: assessment_guide
audience: learner
access_level: public
version: "2.0"
status: current
effective_date: 2026-05-01
owner: Academic Operations
course_code: GAI-401
---

# Generative AI Engineering — Assessment Guide

GAI-401 is assessed mainly through building things: seven assignments, a capstone with a live demo, and a proctored final assessment focused on system design and debugging. This guide describes each part.

## Weighting

| Component | Weight |
|---|---|
| Seven graded assignments (equal weight) | 40% |
| Capstone project, including demo day | 30% |
| Final assessment (proctored, 120 minutes) | 30% |

## Assignments

| # | Brief | Due | AI assistance |
|---|---|---|---|
| 1 | Structured-extraction service for support emails | End of week 2 | Not permitted |
| 2 | Chunking and embedding experiment | End of week 4 | Permitted |
| 3 | Document Q&A with citations and refusals | End of week 6 | Not permitted |
| 4 | Versioned test set and evaluation script | End of week 8 | Not permitted |
| 5 | Judge calibration against 30 hand-labelled answers | End of week 9 | Not permitted |
| 6 | Support agent with an approval step | End of week 11 | Permitted |
| 7 | Prompt-injection red-team report on a peer's system | End of week 12 | Not permitted |

When AI assistance is permitted, you must describe how you used it in your submission notes. Otherwise, the [Academic Integrity Policy](../policies/academic-integrity-policy.md) treats AI-generated work as plagiarism.

### How assignments are graded

- **Automated checks (40% of each assignment):** hidden test questions, format validation and, for Assignment 3 onward, a retrieval and citation evaluation run by the grader.
- **Mentor review (60% of each assignment):** design choices, code quality and the written notes explaining your decisions.

An answer without a citation is marked incorrect in the automated checks for Assignments 3–7, even if the text happens to be right.

## Capstone project

The capstone is an application of your choice built on the techniques from the course. It must include an evaluation with a versioned test set and must be deployed with tracing and cost tracking.

| Criterion | Points |
|---|---|
| System design and retrieval quality | 20 |
| Evaluation: test set, metrics and calibrated judge | 30 |
| Safety: access control, injection defences and data protection | 15 |
| Engineering: deployment, tracing and cost per 1,000 requests | 20 |
| Demo day presentation and answers to questions | 15 |

Demo day takes place in week 16. A learner who can't attend may submit a recorded 10-minute demo within 48 hours, with mentor approval; the recording is scored on the same criterion. The capstone pass mark is 60 points.

## Final assessment

| Section | Content | Share |
|---|---|---|
| A | Multiple-choice questions on retrieval, evaluation and safety | 35% |
| B | System-design scenario: propose and justify an architecture for a described use case | 35% |
| C | Debugging task: diagnose why a provided RAG pipeline gives wrong answers | 30% |

AI tools are never permitted during the final assessment. It opens at the start of week 16; the pass mark is 60%.

## Certificate requirements

To receive the GAI-401 Certificate of Achievement you need an overall grade of at least 60%, a passed final assessment (60% or more), at least 75% attendance, all seven assignments submitted and a passed capstone. See [Certificate Eligibility](../certificates/certificate-eligibility.md). GAI-401 certificates show your capstone project title.

## Common reasons learners lose marks

- Evaluating on questions that were also used while building the system
- Reporting an automated judge's scores without checking its agreement with human labels
- Capstones without a refusal path for questions the documents don't answer
- Missing the API allowance limits and running out of calls before the capstone; plan usage from week 13
