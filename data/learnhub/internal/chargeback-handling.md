---
document_id: LH-INT-007
title: Chargeback Handling
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "2.0"
status: current
effective_date: 2026-04-01
owner: Finance Operations
---

# Chargeback Handling

**Audience:** Internal Support Agents
**Access:** Internal

A chargeback is a payment dispute raised by a learner (or cardholder) with their bank. The bank takes the money back from LearnHub while it investigates. Chargebacks are owned by Finance Operations; this document explains what agents must and must not do.

## How chargebacks appear

PayRail notifies Finance Operations, and the order in Ledger shows a red **Chargeback open** badge. Access Manager automatically suspends access to the disputed course; the learner sees a banner explaining that access is paused because of a payment dispute.

## What agents must do

1. **Don't refund** an order with an open chargeback, even if the learner is eligible. Refunding would return the money twice.
2. **Close any open refund request** on the order with the chargeback macro. The public [Payment Terms](../payments/payment-terms.md) explain this to learners.
3. **Tag the ticket `chargeback`** and route to FIN-OPS with any context the learner gives.
4. **Stay neutral.** Don't argue about the dispute or pressure the learner to withdraw it. You may explain that if they withdraw the dispute with their bank, access is restored and they can use the normal refund process.

## If the learner didn't raise it

Sometimes a chargeback is raised by the cardholder when someone else used the card – for example, a parent's card used without permission, or a stolen card. Tag the ticket `chargeback-unauthorised` and route to TS-REVIEW as well as FIN-OPS. The profile will usually receive risk flag RF-02 or RF-06; see [Risk Flag Reference](risk-flag-reference.md).

## Evidence (Finance Operations)

Finance Operations responds to the bank within **7 calendar days** of the notification with:

- the order and invoice;
- the terms accepted at checkout, including final-sale status if applicable;
- enrollment date, course consumption and live sessions attended;
- sign-in history (dates, devices and approximate locations);
- any support conversations about the order.

## Outcomes

| Outcome | Effect |
|---|---|
| Decided in the learner's favour | Order marked refunded; enrollment ends; no certificate |
| Decided in LearnHub's favour | Access restored within 1 business day; the order stays paid |
| Learner withdraws the dispute | Access restored within 1 business day of the bank's confirmation |

A second chargeback on the same account within 12 months triggers a Trust & Safety review, regardless of outcome.

## What to tell the learner

Use the chargeback macro. It explains that access is paused while the bank reviews the dispute, that the bank's decision will be applied either way, and that withdrawing the dispute with the bank restores access within 1 business day. Don't speculate about how the bank will decide.

## Example

A learner raises a chargeback on a GAI-401 order two weeks after the cohort started, and also has a refund request under review. The agent closes the refund request with the chargeback macro, tags the ticket `chargeback`, and routes it to FIN-OPS. If the learner later withdraws the dispute with their bank, access is restored, and the learner may submit a new refund request, which is assessed on its original dates.

## Frequently asked questions

**The learner says they didn't mean to raise a chargeback.** Explain that they need to withdraw it with their bank; LearnHub can't cancel it. Access is restored once the bank confirms.

**Can we suspend the whole account?** No. Only the disputed course is suspended, unless Trust & Safety decides otherwise.
