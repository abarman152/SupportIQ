---
document_id: LH-INT-005
title: Refund Escalation Procedure
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "3.0"
status: current
effective_date: 2026-08-01
owner: Finance Operations
---

# Refund Escalation Procedure

**Audience:** Internal Support Agents
**Access:** Internal

## Purpose

Most refunds are decided by L1 agents using the Ledger eligibility screen. This procedure covers the refunds that need someone else's decision: requests above L1 authority, case-by-case exceptions, appeals against a declined refund, and refunds blocked by a risk flag or chargeback. It explains what to collect, where to route and what to tell the learner, so that escalated refunds are decided quickly and consistently.

## When a refund must be escalated

| Situation | Route to | Queue |
|---|---|---|
| In-policy refund above ₹25,000 | Support Lead | REF-L2 |
| Case-by-case exception (outage, medical, bereavement, material difference) | Support Lead | REF-EXC |
| Learner appeals a declined refund | Support Lead | REF-L2 |
| Exception above ₹25,000 already approved by a Support Lead | Finance Ops Manager | FIN-OPS |
| Any refund on a profile with a risk flag | Trust & Safety | TS-REVIEW |
| Any refund on an order with an open chargeback | Finance Operations | FIN-OPS |
| Mismatch between PayRail and the learner's bank records | Finance Operations | FIN-OPS |

Always-apply exceptions (duplicate payment, failed enrollment, accidental repeat purchase, cancelled cohort) are **not** escalated if the facts can be verified; L1 processes them. See [Refund Approval Authority](refund-approval-authority.md).

## Step 1: Check the basics

Before escalating, confirm and record:

- the order ID, purchase date and amount paid, including any credits and coupon;
- the policy version that applies (v3.0 for purchases from 1 August 2026, v2.0 before);
- the Ledger eligibility result (tier and the reason: window, consumption, sessions or assessment started);
- payment method, and whether the order was on EMI;
- whether the order is final sale;
- risk flags on the profile and chargeback status on the order.

If Ledger shows the request is eligible and within your authority, you don't need to escalate – approve it.

## Step 2: Collect what the decision-maker needs

### For case-by-case exceptions

| Exception | Collect |
|---|---|
| Extended platform outage | Dates the learner couldn't access the course; related ticket numbers; status page incident IDs from the Status admin tool; access logs from Access Manager showing failed loads |
| Serious illness or hospitalisation | Medical document covering the period (no diagnosis needed); whether a deferral was offered and why it doesn't work for the learner |
| Bereavement | A short statement; a document only if the learner offers one. Don't demand a death certificate. |
| Material difference from description | What was advertised (course page snapshot from the order date, available in Ledger) and what is missing |

Documents must be uploaded through the secure upload link, not as email attachments. Redact them after the decision; see [PII Handling Guidelines](pii-handling-guidelines.md).

### For appeals

- The original decline reason and the macro used.
- The learner's argument in their own words.
- Any new facts, such as a lesson activity log showing autoplay.

## Step 3: Write the escalation note

Use the escalation note format in the [Support Escalation Matrix](support-escalation-matrix.md). Add a **recommended outcome** with one of these options, and the reasoning:

- full refund;
- prorated refund (state the calculation, based on the portion of the program remaining);
- remaining value as LearnHub Credits;
- deferral instead of refund;
- decline.

Set the ticket to **On hold** and route it to the correct queue.

## Step 4: Tell the learner

Send the escalation acknowledgment macro (M-GEN-01) with the timeline:

- Support Lead decisions on exceptions: within **5 business days** (this matches the public Refund Exceptions article).
- Support Lead decisions on appeals and higher-value in-policy refunds: within **3 business days**.
- Risk reviews: use the additional-review macro (M-RISK-01), which gives a timeline of up to 5 business days and does **not** mention a risk flag.

Don't hint at the likely outcome, even if you think it's obvious.

## Step 5: How Support Leads decide

Support Leads apply these principles:

1. **Consistency.** Similar cases should get similar outcomes. Check the REF-EXC decision log for precedent.
2. **Deferral first for cohort learners with medical reasons.** A free medical deferral keeps the learner's place; offer it before a refund unless the learner can't return at all.
3. **Proration.** Prorated refunds are based on the share of the program remaining at the date the problem began, not the date of the request.
4. **Credits as a middle ground.** When a refund isn't justified but the learner has been genuinely affected, offering the remaining value as credits is acceptable. It must be presented as an option, not a condition.
5. **Document the reason** in Ledger and in the REF-EXC decision log.

Support Leads may also approve goodwill alongside a decline; see [Compensation and Goodwill Rules](compensation-and-goodwill-rules.md).

## Step 6: After the decision

- **Approved:** the Support Lead (or Finance Ops Manager) approves in Ledger. The owning agent sends the approval macro (M-REF-01), which includes the timeline from [Refund Processing Time](../refunds/refund-processing-time.md) as published.
- **Declined:** the owning agent sends the decline macro with the specific reason and tells the learner they can use [Grievance Redressal](../support/grievance-redressal.md) if they remain unhappy. Declined appeals can't be appealed again at L2.
- Set the disposition code (RES-REFUND or RES-DECLINED) and close.

## Common mistakes

- Escalating an always-apply exception that L1 could have processed.
- Escalating without the Ledger eligibility result.
- Telling the learner "your refund will be approved" before a decision.
- Accepting medical documents by email attachment.
- Mentioning a risk flag, fraud review or "suspicious activity" to the learner.

## Worked scenarios

**Scenario 1 – FSW-301, full refund above L1 authority.** A learner asks for a refund two days before their FSW-301 cohort starts. Ledger shows 100% eligibility for ₹49,999. The refund is in policy but above ₹25,000, so the agent prepares it, records the Ledger result and routes to REF-L2. The Support Lead approves within 3 business days.

**Scenario 2 – Medical exception, cohort learner.** A GAI-401 learner is hospitalised in week 5 and asks for a refund. The agent collects the medical document through the secure link and notes that a free medical deferral is available. The learner confirms they can rejoin in four months, so the Support Lead offers the deferral instead of a refund and the learner accepts. No refund is issued.

**Scenario 3 – Autoplay dispute.** A learner's PDA-101 refund was declined at 26% consumption. The lesson activity log shows eight lessons completed within twenty minutes overnight with no interaction. The agent routes the appeal with the log attached; the Support Lead overrides the Ledger calculation, records the reason, and approves the refund.

**Scenario 4 – Flagged profile.** A learner requests an in-policy refund, but the profile shows RF-01. The agent does not approve, tags `risk-hold`, routes to TS-REVIEW and sends M-RISK-01. The agent does not mention the refund history to the learner.
