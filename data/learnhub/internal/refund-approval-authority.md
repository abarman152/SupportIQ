---
document_id: LH-INT-004
title: Refund Approval Authority
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "3.0"
status: current
effective_date: 2026-08-01
owner: Finance Operations
---

# Refund Approval Authority

**Audience:** Internal Support Agents
**Access:** Internal

This document sets out who can approve which refunds and credits. Limits apply to the **amount being refunded**, not the order value. A 50% refund on a ₹49,999 FSW-301 order is ₹24,999.50, which is within L1 authority.

## Authority limits

| Type | L1 Support Agent | Support Lead | Finance Ops Manager |
|---|---|---|---|
| In-policy refund (meets the Course Refund Policy) | Up to ₹25,000 | Up to ₹75,000 | Any amount |
| Always-apply exception: duplicate payment, failed enrollment, accidental repeat purchase, cancelled cohort | Any amount, after verification | – | Required only if PayRail and the learner's bank disagree |
| Case-by-case exception: outage, medical, bereavement, material difference | Not allowed – route to Support Lead | Up to ₹25,000 | Above ₹25,000 (after Support Lead approval) |
| Plus refund within Plus rules | Any amount | – | – |
| Refund of a web Plus charge where the learner was also billed by Apple for the same period | Any amount | – | – |

The "any amount, after verification" rule for always-apply exceptions exists because learners are entitled to these refunds and delays cause harm. Verification means confirming the facts in PayRail or Access Manager, not a judgement call.

## Before approving any refund

1. Check the learner profile for risk flags. If any RF flag is present, **stop** and follow the [Risk Flag Reference](risk-flag-reference.md), even for an in-policy refund.
2. Confirm the policy version that applies from the order's purchase date (v3.0 from 1 August 2026, v2.0 before).
3. Confirm eligibility in Ledger: the refund screen shows consumption or sessions attended and the calculated tier.
4. Check for an open chargeback on the order. If one exists, do not refund; see [Chargeback Handling](chargeback-handling.md).
5. For EMI orders, confirm the refund goes to the lender; Ledger handles this automatically.

## Overriding the Ledger calculation

Ledger calculates eligibility from system data. L1 agents may not override it. Support Leads may override it when system data is demonstrably wrong – for example, autoplay marked lessons as completed while the learner was away, confirmed by the lesson activity log. The override reason must be recorded in Ledger.

## Credits instead of cash

Learners may choose credits instead of a refund to their payment method. Agents may **offer** credits as an option, but must never pressure a learner into choosing credits or imply that a cash refund is unavailable when it is.

## Goodwill is separate

Goodwill credits and free access extensions are not refunds and have their own limits; see [Compensation and Goodwill Rules](compensation-and-goodwill-rules.md).

## Audit

Finance Operations audits a random 5% of approved refunds each month, and all refunds above ₹50,000. Agents whose approvals show repeated policy errors receive coaching and may have their approval limit reduced temporarily.

Related: [Refund Escalation Procedure](refund-escalation-procedure.md).

## Examples

| Situation | Who approves |
|---|---|
| 100% refund of PDA-101 (₹6,999), in policy | L1 agent |
| 100% refund of GAI-401 (₹34,999) before the cohort starts | Support Lead |
| 50% refund of FSW-301 (₹24,999.50) in the second week | L1 agent |
| Duplicate capture of ₹59,999 on a career-track order | L1 agent after verifying in PayRail |
| Medical exception, prorated ₹18,000 on AML-301 | Support Lead |
| Outage exception, ₹30,000 | Support Lead, then Finance Ops Manager |
