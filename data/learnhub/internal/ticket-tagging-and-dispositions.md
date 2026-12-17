---
document_id: LH-INT-017
title: Ticket Tagging and Dispositions
category: internal
doc_type: reference
audience: support_agent
access_level: internal
version: "1.5"
status: current
effective_date: 2026-04-01
owner: Support Operations
---

# Ticket Tagging and Dispositions

**Audience:** Internal Support Agents
**Access:** Internal

Tags and dispositions feed the reports that Support Leads use to spot documentation gaps and product problems – including the weekly "top unanswered questions" report. Tag accurately.

## Category tags (one required)

`cat-refund`, `cat-payment`, `cat-emi`, `cat-enrollment`, `cat-access`, `cat-course-content`, `cat-exam`, `cat-certificate`, `cat-attendance`, `cat-account`, `cat-technical`, `cat-mobile`, `cat-promotion`, `cat-plus`, `cat-complaint`, `cat-other`

## Special tags (as applicable)

| Tag | Meaning |
|---|---|
| `p1-incident` | Linked to a P1 incident |
| `risk-hold` | Routed to Trust & Safety because of a risk flag |
| `chargeback` / `chargeback-unauthorised` | Order has a chargeback |
| `cert-correction` | Certificate correction request |
| `noshow-emergency` | Emergency exam no-show |
| `kb-gap` | The Help Centre didn't answer the learner's question, or answered it wrongly |
| `repeat-contact` | The learner has contacted us about the same issue before |
| `hinglish` | The conversation was mainly in Hindi or Hinglish |

Always add `kb-gap` when you had to answer something the Help Centre doesn't cover. These tickets drive new articles.

## Disposition codes (one required at close)

| Code | Meaning |
|---|---|
| RES-FIXED | Problem resolved by an action we took |
| RES-INFO | Question answered; no action needed |
| RES-REFUND | Refund processed |
| RES-DECLINED | Request declined under policy |
| RES-ESCALATED | Handed to another team and closed at L1 |
| RES-DUP | Duplicate ticket merged |
| RES-NORESP | Closed because the learner didn't reply |

Tickets can't be closed in Helm without a category tag and a disposition code.
