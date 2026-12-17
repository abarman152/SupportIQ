---
document_id: LH-INT-013
title: Enrollment Reconciliation SOP
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "2.0"
status: current
effective_date: 2026-04-01
owner: Finance Operations
---

# Enrollment Reconciliation SOP

**Audience:** Internal Support Agents
**Access:** Internal

Use this procedure when PayRail shows a payment as **CAPTURED** but the learner has no enrollment – the "Paid – enrollment pending" situation described publicly in [Amount Debited but Order Failed](../payments/amount-debited-order-failed.md). Priority is **P2**.

## Background

An automated reconciliation job runs every 15 minutes and links late payment confirmations to their orders. It resolves over 98% of cases within 2 hours. Cases reach Support when the job fails – most often because the learner closed checkout before redirection and the order expired, or because the confirmation arrived after the 48-hour order window.

## Steps

1. **Confirm the capture** in PayRail using the [Payment Investigation SOP](payment-investigation-sop.md). Don't reconcile anything that isn't CAPTURED.
2. **Check for an existing enrollment** on any account the learner might own (search Helm by email, phone and payment ID). If the course is on a different account, this is a wrong-account case, not a reconciliation.
3. **Ask the learner what they want:** the enrollment or a full refund. Both are guaranteed by policy regardless of the refund window or final-sale status.
4. **To enroll:** in Access Manager, open **Orders → Reconcile**, enter the order ID and payment ID and select **Link and enroll**.
   - For cohort programs, the original batch is honoured even if it is full. Use **Seat override – reconciliation**, which is allowed only for this purpose.
   - If the cohort has already started, the enrollment date is set to today. Sessions before today are excluded from the learner's attendance, as for late enrollment. The refund window is counted from the enrollment date.
   - For cardless EMI, check the FlexiPay loan shows as disbursed before enrolling.
5. **To refund:** process a full refund in Ledger with reason code ENR-FAIL. This is an always-apply exception and doesn't need escalation at any amount.
6. **Confirm with the learner** using macro M-ENR-01 (enrolled) or M-REF-01 (refunded).
7. **Record** the PayRail status and action in an internal note and set disposition RES-FIXED or RES-REFUND.

## When to escalate

- The payment is CAPTURED but no order exists in Ledger at all → FIN-OPS.
- **Reconcile** returns an error → FIN-OPS, with a screenshot of the error.
- More than 5 reconciliation tickets in an hour → possible reconciliation job failure; declare P1 and notify ENG-ONCALL.

## Don't

- Don't ask the learner to pay again.
- Don't create a new order to enroll the learner; always link the captured payment to the original order so invoices and refunds stay correct.

## Example

A learner paid ₹14,999 for DSA-201 by UPI at 22:50 on the day regular enrollment closed. PayRail shows CAPTURED at 22:51, but the confirmation reached Ledger only after the order's 30-minute seat hold had expired at 23:20, so no enrollment was created. The learner contacts support the next morning. The agent confirms the capture, asks the learner's preference (enrollment), runs **Reconcile** with a seat override because the weekend batch has since filled, and sends M-ENR-01. The cohort hasn't started, so there are no attendance or refund-date adjustments.

If the learner had instead asked for a refund, the agent would process it in Ledger with ENR-FAIL; no escalation is needed at any amount.
