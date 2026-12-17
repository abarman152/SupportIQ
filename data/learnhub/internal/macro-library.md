---
document_id: LH-INT-016
title: Macro Library
category: internal
doc_type: reference
audience: support_agent
access_level: internal
version: "2026.3"
status: current
effective_date: 2026-08-01
owner: Support Operations
---

# Macro Library

**Audience:** Internal Support Agents
**Access:** Internal

Macros are approved reply templates in Helm. They keep answers accurate and consistent with the current policies. Always personalise the greeting and fill every placeholder; never send a macro with a placeholder like {course_name} left in it.

Macros were updated for Course Refund Policy v3.0 and Certificate Eligibility v2.0 on 1 August 2026. Macros with the suffix "-v2" are for orders still under Refund Policy v2.0.

## Refunds

| Code | Name | Use when |
|---|---|---|
| M-REF-01 | Refund approved | Any approved refund. Includes the refund reference and the timeline for the payment method. |
| M-REF-02 | Declined – outside window | Request made after the 7-day window (self-paced) or after day 14 (cohort) |
| M-REF-02-v2 | Declined – outside window (v2.0) | Same, for orders under v2.0 (14-day window) |
| M-REF-03 | Declined – consumption | Self-paced consumption over 20% or final assessment started |
| M-REF-04 | Declined – final sale | Flash-sale (50%+) or FINAL coupon orders, when no exception applies |
| M-REF-05 | Partial refund – cohort | 50% tier approved; explains how the amount was calculated |
| M-REF-06 | EMI refund explanation | Any refund on an EMI order; explains payment to the lender |

## Payments

| Code | Name | Use when |
|---|---|---|
| M-PAY-01 | Bank reversal | PayRail shows FAILED or REVERSED; explains that the bank returns the money in 5–7 business days |
| M-PAY-02 | Duplicate refunded | Duplicate capture refunded |
| M-PAY-03 | Pending – please wait | PayRail shows PENDING for less than 48 hours |
| M-PAY-04 | Invoice corrected | Invoice correction completed |

## Enrollment and access

| Code | Name | Use when |
|---|---|---|
| M-ENR-01 | Enrollment fixed | After reconciliation or a wrong-account fix |
| M-ENR-02 | Transfer confirmed | Cohort transfer processed |
| M-ENR-03 | Switch confirmed | Course switch processed |
| M-ENR-04 | Cohort cancelled – options | Cohort cancellation; used in bulk by the runbook |

## Exams and certificates

| Code | Name | Use when |
|---|---|---|
| M-EXM-01 | Incident received | Exam incident report received; decision in 3 business days |
| M-EXM-02 | Grade questions | Learner disputes a grade; points to the mentor and re-evaluation |
| M-CRT-01 | Correction done | Certificate correction completed |
| M-CRT-02 | Certificate timeline | Certificate not yet generated but still within timeline |

## General

| Code | Name | Use when |
|---|---|---|
| M-GEN-01 | Escalation acknowledgment | Any escalation; states who will review and the timeline |
| M-GEN-02 | Content question redirect | Course content question; points to the Doubt Forum |
| M-GEN-03 | Verification needed | Learner hasn't passed verification yet |
| M-RISK-01 | Additional review | Request on hold for Trust & Safety review; up to 5 business days. Never mention risk or fraud. |
| M-INC-01 | Incident update | Linked tickets during a P1 incident |

## Writing your own reply

If no macro fits, write your own using the [Agent Tone and Writing Guide](agent-tone-and-writing-guide.md). If you find yourself writing the same custom reply often, suggest a new macro to your Support Lead.

## Retired macros

M-REF-07 ("Refund within 14 days") was retired on 1 August 2026 when Refund Policy v3.0 took effect. Do not use saved copies of it.

## Maintaining macros

Macros are owned by Support Operations. When a public policy changes, the owner updates the affected macros before the policy's effective date and announces the change in #support-floor. Agents who spot an inaccurate macro should flag it immediately rather than editing their own saved copy.

Macros in Hindi are available for M-REF-01, M-REF-02, M-PAY-01 and M-GEN-01; use them when the learner writes in Hindi.
