---
document_id: LH-INT-003
title: Support Escalation Matrix
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "3.0"
status: current
effective_date: 2026-08-01
owner: Support Operations
---

# Support Escalation Matrix

**Audience:** Internal Support Agents
**Access:** Internal

This matrix tells you who owns each type of issue after L1, when to escalate and which queue to use. When in doubt, escalate to the Support Lead on shift rather than guessing – a well-documented escalation is always better than a wrong decision.

## Escalation levels

| Level | Who | Typical role |
|---|---|---|
| L1 | Support Agent | First contact; resolves within authority |
| L2 | Support Lead | Exceptions, higher-value approvals, complaints, appeals of L1 decisions |
| Specialist | Finance Operations (FIN-OPS), Academic Operations (ACAD-OPS), Trust & Safety (TS-REVIEW), Engineering on-call (ENG-ONCALL), Career Services (CAREER) | Decisions that require their systems or authority |
| L3 | Grievance Officer | Formal grievances after L2 (learner-initiated) |

## Matrix by issue type

### Payments and refunds

| Issue | L1 action | Escalate to | When |
|---|---|---|---|
| In-policy refund ≤ ₹25,000 | Approve in Ledger | – | – |
| In-policy refund > ₹25,000 | Prepare and recommend | Support Lead | Always |
| Refund exception (case-by-case) | Collect details and documents | Support Lead | Always |
| Exception > ₹25,000 approved by Support Lead | – | FIN-OPS manager sign-off | After Support Lead approval |
| Payment captured, not enrolled | Reconcile per [Enrollment Reconciliation SOP](enrollment-reconciliation-sop.md) | FIN-OPS | Capture not visible in Ledger after 24 hours |
| Duplicate payment not auto-refunded | Verify both captures in PayRail; process refund | FIN-OPS | PayRail shows only one capture but the learner's bank shows two debits |
| Bank reversal not received after 7 business days | Share payment status and UTR | FIN-OPS | Learner's bank claims funds were sent to LearnHub |
| Chargeback raised | Don't refund; tag `chargeback` | FIN-OPS | Always; see [Chargeback Handling](chargeback-handling.md) |
| FlexiPay loan status or closure | Check Partner Portal | FIN-OPS | Closure not confirmed 15 business days after refund |
| Refund returned by bank | – | FIN-OPS | Always |

### Enrollment and access

| Issue | L1 action | Escalate to | When |
|---|---|---|---|
| Batch change, cohort transfer, course switch within rules | Process in Access Manager | – | – |
| Transfer fee waiver | – | Support Lead | Learner requests with a reason |
| Prerequisite waiver request | Collect profile | ACAD-OPS | Always (L1 can't waive) |
| Deferral request | Check completeness | ACAD-OPS | Always; see [Medical Deferral Verification](medical-deferral-verification.md) |
| Cohort cancelled | Use cancellation macros | ACAD-OPS / Support Lead | Per [Cohort Cancellation Runbook](cohort-cancellation-runbook.md) |
| Access extension beyond 14 days without payment | – | Support Lead | Always |

### Exams, grades and certificates

| Issue | L1 action | Escalate to | When |
|---|---|---|---|
| Exam check-in or extension problem during a slot | Troubleshoot live via Exam Help | ENG-ONCALL | Multiple learners affected (P1) |
| Exam incident report | Intake per [Exam Incident Review Procedure](exam-incident-review-procedure.md) | ACAD-OPS | Always |
| Emergency no-show | Collect documents within 48 hours | ACAD-OPS | Always |
| Grade disagreement | Point to mentor and re-evaluation | – | L1 never escalates grades |
| Attendance dispute | Point to the dispute form | ACAD-OPS | Only if the form fails |
| Certificate not generated after timeline | Check requirements in Access Manager | ACAD-OPS | All requirements met and timeline passed |
| Certificate correction | Process per [Certificate Correction Handling](certificate-correction-handling.md) | ACAD-OPS | Legal name change with documents; disputed spelling |
| Printed certificate lost or damaged | Log replacement request | ACAD-OPS (fulfilment) | Always |

### Accounts and security

| Issue | L1 action | Escalate to | When |
|---|---|---|---|
| Lost access to email and phone | Start identity verification | – | Resolve at L1 after verification |
| Suspected account takeover | Lock sessions in Access Manager; force password reset | TS-REVIEW | Always (P2) |
| Risk flag present | Stop; don't disclose | TS-REVIEW | Always; see [Risk Flag Reference](risk-flag-reference.md) |
| Suspension appeal | Acknowledge | TS-REVIEW | Always |
| Account-sharing report from a learner | Record details | TS-REVIEW | Always |

### Technical

| Issue | L1 action | Escalate to | When |
|---|---|---|---|
| Individual playback, app or labs problem | Troubleshoot using Help Centre guides | ENG (normal ticket) | Reproducible and not in the Known Issues Register |
| Widespread outage | Declare P1 | ENG-ONCALL | 10+ similar tickets in 1 hour, or status page incident |

### Complaints and conduct

| Issue | L1 action | Escalate to | When |
|---|---|---|---|
| Learner asks for a supervisor | Summarise and escalate | Support Lead | Always, within the same business day |
| Complaint about a mentor or instructor | Record facts | Support Lead | Always |
| Abusive learner | Follow [Abusive or Threatening Learners](abusive-or-threatening-learners.md) | Support Lead / TS-REVIEW | Per that procedure |
| Placement assistance questions | Share public info | CAREER | Eligibility disputes |

## How to write an escalation

Every escalation note in Helm must contain:

1. **Summary** – one or two sentences.
2. **Learner and order details** – learner ID, course code, cohort and batch, order ID, payment ID.
3. **What the learner is asking for.**
4. **What you checked** – with results (for example, "PayRail: CAPTURED at 14:02; Access Manager: no enrollment").
5. **Your recommendation**, if you have one, and the policy it's based on.
6. **What you've told the learner** and any timeline you've given.

Tickets escalated without these details are returned to the agent.

## Telling the learner

Tell the learner who will review their case and the expected timeline, using the escalation acknowledgment macro. Don't predict the outcome.

## Worked examples

- **"My exam is tomorrow and I'm locked out."** The learner lost access to their email and phone. This is P2 because of the exam. Start V3 identity verification immediately and tell the learner honestly that recovery can take up to 3 business days; if it can't be completed before the slot, help them reschedule while it is still more than 12 hours away.
- **Duplicate charge on a ₹49,999 order.** PayRail shows two captures on one order. This is an always-apply exception: L1 processes the refund of the second capture without escalating, whatever the amount.
- **Learner unhappy with a declined appeal.** The Support Lead has already decided the appeal. Don't escalate to L2 again; explain the [Grievance Redressal](../support/grievance-redressal.md) route to the Grievance Officer.
- **Mentor not replying in the Doubt Forum for four days.** Record the course, cohort and thread links and escalate to the Support Lead as a complaint about staff; Academic Operations is informed by the Support Lead.

## Out-of-hours escalations

Outside chat hours, Support Leads are on call only for P1 incidents. P2 tickets raised on Sundays or holidays are picked up at the start of the next shift, except exam-related P2s during open exam slots, which go to the Exam Help team.

## When not to escalate

Escalation is for decisions outside your authority or knowledge, not for uncomfortable conversations. Don't escalate simply because a learner is unhappy with a correct in-policy decline; explain the decision clearly, offer the options that exist, and mention the grievance route. Escalate if the learner explicitly asks for a Support Lead – that request is always honoured the same business day.

## Keeping the learner informed while escalated

The owning agent stays responsible for communication until the ticket is closed, even while it is On hold with another team. If a specialist team hasn't responded within its target, send the learner a short update with a revised expectation rather than waiting in silence, and record the update in an internal note so the next agent knows what was promised.
