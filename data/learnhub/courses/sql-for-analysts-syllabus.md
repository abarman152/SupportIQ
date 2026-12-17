---
document_id: LH-CRS-020
title: SQL for Analysts — Detailed Syllabus
category: courses
doc_type: syllabus
audience: learner
access_level: public
version: "1.5"
status: current
effective_date: 2026-02-15
owner: Academic Operations
course_code: SQL-101
---

# SQL for Analysts — Detailed Syllabus

SQL-101 is a self-paced course of 24 lessons (about 16 hours) with a recommended pace of **4 weeks**. All exercises run against a PostgreSQL practice warehouse in LearnHub Labs containing sales, marketing and HR tables for a fictional retailer. The course was written and recorded by [Rohan Deshpande](../faculty/rohan-deshpande.md).

## Week 1 — Querying a single table (Lessons 1–6)

1. What a data warehouse is and how the practice warehouse is organised
2. `SELECT`, column aliases and `LIMIT`
3. Filtering with `WHERE`: comparisons, `IN`, `BETWEEN` and `LIKE`
4. Handling `NULL` correctly
5. Sorting and removing duplicates
6. Calculated columns and `CASE` expressions

## Week 2 — Aggregation and joins (Lessons 7–13)

7. `COUNT`, `SUM`, `AVG`, `MIN` and `MAX`
8. `GROUP BY` and `HAVING`
9. Inner joins
10. Left joins and finding missing matches
11. Joining more than two tables
12. The row-duplication trap: why totals go wrong after a join, and how to check
13. Practice set: weekly sales report

## Week 3 — Subqueries, CTEs and window functions (Lessons 14–20)

14. Subqueries in `WHERE` and `FROM`
15. Common table expressions for readable queries
16. Window functions: `ROW_NUMBER`, `RANK` and `DENSE_RANK`
17. Running totals and moving averages
18. `LAG` and `LEAD` for period-over-period comparisons
19. Date functions and building a calendar of periods
20. Practice set: customer retention by signup month

## Week 4 — Reporting (Lessons 21–24)

21. Designing a KPI: definition, grain and edge cases
22. Building a monthly KPI report step by step
23. Query readability and basic performance habits
24. Course wrap-up and a checklist for reviewing someone else's query

## Final assessment

A 45-minute unproctored assessment with multiple-choice questions and five query-writing tasks against the practice warehouse. The pass mark is 60%. There are no graded assignments; lesson practice sets are for learning only.

SQL-101 is also the second component of the [Data Science Career Track](data-science-career-track.md), where it is scheduled for weeks 8–10.
