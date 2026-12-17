---
document_id: LH-INT-020
title: EMI Lender Coordination
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "1.4"
status: current
effective_date: 2026-04-01
owner: Finance Operations
---

# EMI Lender Coordination

**Audience:** Internal Support Agents
**Access:** Internal

LearnHub works with FlexiPay Finance for cardless EMI. Card EMI is handled entirely by the learner's bank, and LearnHub has no visibility of it beyond the original PayRail payment.

## What agents can see

The FlexiPay Partner Portal (read-only for L1) shows, for each loan linked to a LearnHub order: loan status (Approved, Disbursed, Active, Overdue, Closed), tenure, disbursement date and overdue days. It doesn't show the learner's credit score, income or the reason for a rejected application, and agents must never speculate about these.

## Common situations

| Situation | Action |
|---|---|
| Loan approved but order not confirmed | If Disbursed, reconcile per [Enrollment Reconciliation SOP](enrollment-reconciliation-sop.md). If not disbursed after 2 hours, escalate to FIN-OPS. |
| Application rejected | Explain that FlexiPay makes the decision and LearnHub isn't told why. Offer full payment or card EMI. |
| Access suspended for overdue EMI | Check overdue days in the portal. Access is restored automatically within 1 business day of FlexiPay marking the account current. If the learner shows proof of payment and access isn't restored after 1 business day, escalate to FIN-OPS. |
| Refund on a FlexiPay order | Ledger sends the refund to FlexiPay automatically. FlexiPay should issue a closure or revised-schedule letter within 10 business days. |
| Loan not closed 15 business days after refund | Escalate to FIN-OPS with the refund reference; they contact FlexiPay's partner desk. |
| Learner disputes interest, fees or loan terms | Point to FlexiPay's customer support. LearnHub can't change loan terms. |

## Sync of overdue status

FlexiPay sends overdue status to LearnHub daily at 06:00 IST. Suspensions at 30 days overdue and restorations are applied by Access Manager from this feed, not manually. Agents must not lift an EMI suspension manually, even with a payment screenshot; the feed or FIN-OPS must confirm.

## Contacting FlexiPay

Only Finance Operations contacts FlexiPay's partner desk. Learners contact FlexiPay's own customer support; the contact details are shown in the learner's loan agreement and the FlexiPay app.

## Example

A learner's access was suspended for an overdue FlexiPay instalment. They paid the overdue amount the same evening and contact support the next morning. The Partner Portal still shows Overdue, because the daily feed runs at 06:00 IST and FlexiPay may take a day to update. Explain that access is restored within 1 business day of FlexiPay confirming the payment, and set a follow-up for the next day.

## Frequently asked questions

**The learner wants FlexiPay's contact details.** Point them to their loan agreement or the FlexiPay app; don't share the partner-desk contact.

**The learner asks why FlexiPay rejected them.** LearnHub isn't told the reason. Suggest they ask FlexiPay directly and offer other payment options.

**The learner says they paid FlexiPay but access wasn't restored after 2 business days.** Escalate to FIN-OPS with the learner's payment proof and the Partner Portal status, and tell the learner you've asked the team to confirm with FlexiPay.

**A card EMI learner asks us to change their tenure.** Card EMI is managed entirely by the learner's bank. LearnHub can't change tenure, interest or conversion; direct them to their card issuer.
