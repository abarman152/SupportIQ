---
document_id: LH-PAY-011
title: Pending Payments
category: payments
doc_type: help_article
audience: learner
access_level: public
version: "2.0"
status: current
effective_date: 2026-04-01
owner: Finance Operations
---

# Pending Payments

An order shows **Payment pending** when PayRail, LearnHub's payment gateway, has started a payment but has not yet received a final success or failure from your bank. You may see error code LH-E412 (payment verification pending) at checkout.

## How long it lasts

| Time since payment | What's happening |
|---|---|
| Up to 30 minutes | Normal. Most pending payments resolve in this time, especially UPI. |
| 30 minutes to 2 hours | The bank's confirmation is delayed. If the bank confirms success, you are enrolled automatically. |
| 2 to 48 hours | Uncommon. The bank is still investigating. You are enrolled if the payment succeeds. |
| After 48 hours | If still unconfirmed, the payment is marked failed and any debited amount is reversed by your bank. |

You'll get an email and a push notification when the status changes.

## What to do while it's pending

- **Don't pay again** unless you're prepared to be charged twice. If both payments succeed, the second is refunded, but that takes several days; see [Duplicate Payments](duplicate-payments.md).
- For a cohort seat, the seat stays reserved for you while the payment is pending, even after the usual 30-minute hold.
- You can cancel a pending payment; see [Payment Cancellation](payment-cancellation.md).

## After it resolves

- **Success:** you are enrolled and receive an invoice. If you are not enrolled within 2 hours of a success message from your bank, see [Amount Debited but Order Failed](amount-debited-order-failed.md).
- **Failure:** any amount debited is reversed by your bank, usually within 5–7 business days.
