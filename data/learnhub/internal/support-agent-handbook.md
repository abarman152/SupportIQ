---
document_id: LH-INT-001
title: Support Agent Handbook
category: internal
doc_type: handbook
audience: support_agent
access_level: internal
version: "4.0"
status: current
effective_date: 2026-08-01
owner: Support Operations
---

# Support Agent Handbook

**Audience:** Internal Support Agents
**Access:** Internal

## About this handbook

This handbook is the starting point for every L1 Support Agent at LearnHub. It describes the tools you use, how your day is organised, what you can decide on your own and when to hand a case to someone else. Detailed procedures live in their own documents, linked throughout. Public policies in the Help Centre remain the source of truth for what learners are entitled to; internal documents describe **how** we apply them.

Never paste text from an internal document into a reply to a learner. Use the approved macros in the [Macro Library](macro-library.md), which are written for learners.

## Your role

Support Agents (L1) handle chat, email and tickets about:

- accounts and sign-in;
- payments, invoices and EMI questions;
- refunds within policy;
- enrollment, access, transfers, batch changes and switches;
- certificate delivery and corrections;
- exam logistics (booking, check-in problems, incident intake);
- technical troubleshooting for the website, app, LearnHub Live and LearnHub Labs.

You do **not** handle course content questions (redirect to the Doubt Forum), grading disputes (redirect to the mentor and re-evaluation process) or academic-integrity decisions (Academic Operations).

## Tools

| Tool | Used for |
|---|---|
| Helm | Ticketing and learner profile console. Every contact is logged here. |
| Access Manager | Viewing and changing enrollments, access periods, device registrations and suspensions |
| Ledger | Viewing orders, initiating approved refunds and issuing LearnHub Credits |
| PayRail Merchant Dashboard | Looking up payment status by payment ID, order ID or UPI UTR (read-only for L1) |
| Proctor Console | Viewing exam session logs for incident intake (read-only for L1) |
| FlexiPay Partner Portal | Checking cardless EMI loan status (read-only for L1) |
| Status admin | Checking internal incident notes behind the public status page |

Access to each tool is tied to your role. Don't share your login or leave a tool open on an unlocked computer.

## Daily workflow

1. **Start of shift:** read the pinned notes in Helm and the [Known Issues Register](known-issues-register.md). Check the status page for open incidents.
2. **Work your queue in priority order.** Priorities and response targets are in [Ticket Priority and SLA](ticket-priority-and-sla.md). Within the same priority, take the oldest first.
3. **Verify identity before discussing account or payment details.** See [Account Verification for Agents](account-verification-for-agents.md).
4. **Resolve or route.** If you can resolve within your authority, do so. If not, route using the [Support Escalation Matrix](support-escalation-matrix.md).
5. **Tag and set a disposition** on every ticket before closing it; see [Ticket Tagging and Dispositions](ticket-tagging-and-dispositions.md).
6. **Hand over** open chats at the end of your shift with an internal note summarising where things stand.

## Chat concurrency

On chat, you handle up to 3 conversations at once. Drop to 2 during flash sales and the first week of new cohorts, when conversations are longer. If a chat needs investigation that will take more than 10 minutes, tell the learner, convert the chat to a ticket and follow up by email.

## Decision authority at a glance

| Decision | L1 Agent can… | Otherwise |
|---|---|---|
| In-policy refund | Approve up to ₹25,000 | Support Lead up to ₹75,000; Finance Ops Manager above that |
| Always-apply refund exception (duplicate, failed enrollment, repeat purchase, cancelled cohort) | Process after verifying in PayRail or Access Manager | Finance Ops if the PayRail record is unclear |
| Case-by-case refund exception | Collect information and route | Support Lead decides |
| Goodwill credits | Up to ₹500 per ticket | See [Compensation and Goodwill Rules](compensation-and-goodwill-rules.md) |
| Access extension without payment | Up to 14 days, once per enrollment | Support Lead up to 30 days |
| Cohort transfer fee waiver | No | Support Lead, once per learner |
| Void an exam attempt | No | Academic Operations |
| Remove a device outside the 30-day self-service limit | Yes, after verification | – |
| Lift a suspension | No | Trust & Safety |

Details: [Refund Approval Authority](refund-approval-authority.md).

## Risk flags

Some learner profiles in Helm show a risk flag (RF-01 to RF-06). When a flag is present, do not approve refunds, exceptions or goodwill, and do not tell the learner about the flag. Follow the [Risk Flag Reference](risk-flag-reference.md).

## Personal data

Follow the [PII Handling Guidelines](pii-handling-guidelines.md). In short: never ask for or record full card numbers, CVV, OTPs, UPI PINs or passwords; redact ID documents after verification; never move learner data outside Helm.

## Tone

Write the way the [Agent Tone and Writing Guide](agent-tone-and-writing-guide.md) describes: plain, warm, specific, and honest about what we can and can't do. Learners often write in Hinglish; you may reply in Hindi, English or Hinglish, following the learner's lead.

## Difficult conversations

If a learner is abusive or threatening, follow [Abusive or Threatening Learners](abusive-or-threatening-learners.md). You are never expected to tolerate abuse.

## Quality reviews

Support Leads review a sample of five closed tickets per agent each week against the quality scorecard: correct policy applied, identity verified, correct tags, tone, and whether the learner had to contact us again within 7 days about the same issue. Feedback is shared in weekly one-to-ones.

## Frequently used procedures

- [Refund Escalation Procedure](refund-escalation-procedure.md)
- [Payment Investigation SOP](payment-investigation-sop.md)
- [Enrollment Reconciliation SOP](enrollment-reconciliation-sop.md)
- [Exam Incident Review Procedure](exam-incident-review-procedure.md)
- [Certificate Correction Handling](certificate-correction-handling.md)
- [Chargeback Handling](chargeback-handling.md)
- [iOS App Store Billing Cases](ios-app-store-billing-cases.md)
- [EMI Lender Coordination](emi-lender-coordination.md)
- [Medical Deferral Verification](medical-deferral-verification.md)
- [Cohort Cancellation Runbook](cohort-cancellation-runbook.md)
- [Fraud Review Procedure](fraud-review-procedure.md)
- [Instructor Substitution Procedure](instructor-substitution-procedure.md)

## Getting help

Ask in the #support-floor channel first. Support Leads on shift are listed in Helm's header. For anything involving a possible security incident – for example, several learners reporting unauthorised sign-ins – page the Support Lead immediately rather than waiting in the queue.

## Your first two weeks

New agents shadow an experienced agent for their first three shifts, then handle email and tickets only for the rest of the first week. Chat is added in the second week, starting with one conversation at a time. Refund approvals in Ledger are enabled after the new agent passes the refund policy quiz, which covers both v3.0 and v2.0 rules, the consumption rules and the always-apply exceptions. Until then, prepare refunds and ask a buddy agent to approve them.

## Shift handover checklist

- Every open chat is either closed or converted to a ticket with a note.
- Tickets you promised to update today have an update.
- P1 and P2 tickets you own are handed to a named colleague on the next shift, not left in the general queue.
- Anything unusual you noticed – a new error code, several similar complaints – is posted in #support-floor.
