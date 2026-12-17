---
document_id: LH-INT-006
title: Payment Investigation SOP
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "2.2"
status: current
effective_date: 2026-04-01
owner: Finance Operations
---

# Payment Investigation SOP

**Audience:** Internal Support Agents
**Access:** Internal

## Purpose

Use this procedure whenever a learner reports a payment problem: money debited without enrollment, a payment stuck as pending, a suspected duplicate charge, or a reversal that hasn't arrived. The goal is to establish, from PayRail's records, what actually happened to the money before telling the learner anything. Most confusion in payment tickets comes from agents guessing based on the learner's bank statement alone.

## Identifiers you need

Ask the learner for at least one of these, in order of preference:

| Identifier | Format | Where the learner finds it |
|---|---|---|
| Order ID | LH-ORD- + 8 digits | Orders & Billing; confirmation email |
| Payment ID | PRL- + 10 characters | Orders & Billing; PayRail receipt email |
| UPI UTR | 12-digit number | UPI app transaction details; bank statement |
| Card transaction | Date, time, amount and last 4 digits | Bank statement or SMS |

Never ask for full card numbers, CVV, OTP or UPI PIN. A screenshot of the bank app is fine if the learner crops or masks account numbers; if they send an unmasked screenshot, redact it in Helm after use.

## Step 1: Find the payment in PayRail

Search the PayRail Merchant Dashboard by payment ID, order ID or UTR. For card payments without an ID, search by amount and a 30-minute time window, then match the last 4 digits.

## Step 2: Read the PayRail status

| PayRail status | Meaning | What the learner sees |
|---|---|---|
| CREATED | Checkout started; no payment attempt yet | Nothing debited |
| PENDING | Attempt made; waiting for the bank's final response | Payment pending; LH-E412 |
| AUTHORIZED | Bank approved; funds held but not yet captured | Amount on hold |
| CAPTURED | Funds received by LearnHub | Paid |
| FAILED | Bank declined or timed out | Order failed; any debit will be reversed by the bank |
| REVERSED | PayRail or the bank released a hold or debit for a failed payment | Money returned (reversal, not refund) |
| REFUNDED / PARTIALLY_REFUNDED | A refund was sent after capture | Refund initiated; RFD reference exists |

AUTHORIZED payments are normally captured within minutes. An AUTHORIZED payment older than 2 hours is auto-voided by PayRail and becomes REVERSED.

## Step 3: Compare with LearnHub's records

Open the order in Ledger and the learner's enrollments in Access Manager.

| PayRail | Ledger / Access Manager | Diagnosis | Action |
|---|---|---|---|
| CAPTURED | Order Paid, enrollment exists | Working as expected | Check the learner is signed in to the right account |
| CAPTURED | Order "Paid – enrollment pending" or no enrollment | Late confirmation, reconciliation missed | Follow [Enrollment Reconciliation SOP](enrollment-reconciliation-sop.md) |
| CAPTURED | No order found in Ledger | Payment not linked to an order | Escalate to FIN-OPS with the payment ID (P2) |
| PENDING (< 48 hours) | Payment pending | Bank hasn't responded | Tell the learner to wait; don't advise paying again |
| PENDING (≥ 48 hours) | Payment pending | Stuck | Escalate to FIN-OPS; PayRail will force-fail and reverse |
| FAILED or REVERSED | Order Failed | Bank reversal | Explain reversal timeline (5–7 business days from the failed attempt) using macro M-PAY-01 |
| Two CAPTURED payments on one order | Order Paid | Duplicate | Check whether auto-refund already ran (REFUNDED on the second); if not, process the refund per [Duplicate Payments](../payments/duplicate-payments.md) |
| CAPTURED on two separate orders for the same course | Two enrollments or one merged | Accidental repeat purchase | Refund the later order if reported within 30 days |

## Step 4: Reversal not received

If PayRail shows FAILED or REVERSED and the learner says the money hasn't come back after 7 business days:

1. Share the PayRail reversal reference (shown on the payment record) with the learner so their bank can trace it.
2. Ask the learner to raise it with their bank first. LearnHub never received the money, so there is nothing to refund.
3. If the bank insists the funds were settled to LearnHub, escalate to FIN-OPS with the bank's written response. FIN-OPS checks the PayRail settlement report.

## Step 5: EMI payments

- **Card EMI:** appears in PayRail as a normal card CAPTURED payment with an EMI flag. The EMI conversion itself is done by the bank; LearnHub can't see it.
- **FlexiPay cardless EMI:** the payment is CAPTURED when FlexiPay disburses the loan. If the learner says the loan was approved but the order failed, check the FlexiPay Partner Portal for the disbursement status. A loan approved but not disbursed within 2 hours should be escalated to FIN-OPS, who coordinate with FlexiPay; see [EMI Lender Coordination](emi-lender-coordination.md).

## Step 6: Widespread problems

If you see 10 or more similar payment tickets within an hour – for example, many UPI payments stuck in PENDING for one bank – declare a P1 as described in [Ticket Priority and SLA](ticket-priority-and-sla.md) and check the [Known Issues Register](known-issues-register.md). Use the incident macro rather than investigating each ticket individually until ENG-ONCALL or FIN-OPS gives guidance.

## Step 7: Record your findings

Add an internal note with the PayRail status, the timestamp and the action taken, tag the ticket `cat-payment`, and set the disposition. Future agents rely on this note if the learner comes back.

## What not to say

- Don't tell the learner "LearnHub has your money" unless PayRail shows CAPTURED.
- Don't promise a date for a bank reversal – give the typical range and explain it's controlled by the bank.
- Don't suggest paying again while a payment is PENDING.

## Worked examples

- **UPI, debited, order failed.** The learner shares a UTR. PayRail shows FAILED at 20:14 with a reversal reference. Ledger shows the order as Failed. Diagnosis: bank reversal. Send M-PAY-01 with the reversal reference and the 5–7 business day range. Don't raise a refund.
- **Card, "paid twice".** PayRail shows one CAPTURED payment and one AUTHORIZED payment from 3 hours ago on the same order. The AUTHORIZED hold will be auto-voided (it is older than 2 hours and will become REVERSED). Explain that the second amount is a temporary hold that the bank releases, not a second charge.
- **FlexiPay, "loan approved but no course".** The Partner Portal shows the loan as Approved but not Disbursed for 40 minutes. Tell the learner disbursement is in progress and to wait until 2 hours have passed before contacting us again; set the ticket to Pending with a follow-up reminder.

## Related procedures

[Chargeback Handling](chargeback-handling.md) covers disputed payments, and [Refund Approval Authority](refund-approval-authority.md) covers who can approve the refunds that follow an investigation.
