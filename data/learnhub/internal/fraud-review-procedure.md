---
document_id: LH-INT-009
title: Fraud Review Procedure
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "2.0"
status: current
effective_date: 2026-06-01
owner: Trust & Safety
---

# Fraud Review Procedure

**Audience:** Internal Support Agents and Trust & Safety
**Access:** Internal

## Purpose

This procedure describes how Trust & Safety reviews cases routed to the TS-REVIEW queue: risk-flagged requests, suspected account sharing, suspected account takeovers, promotion abuse and payment fraud. Support Agents need to understand it so they can route cases well and set the right expectations with learners; the review itself is done by Trust & Safety analysts.

## Principles

- **Presume good faith.** Most flagged activity has an innocent explanation: travel, VPNs, shared family devices, a new phone.
- **Decide on evidence, not on a single signal.** A flag starts a review; it never decides one.
- **Proportionate response.** Use the lightest action that addresses the risk.
- **Don't tip off.** Learners are not told which signals were reviewed while a review is open, to prevent gaming. After the decision, they are told the outcome and the rule that applied.
- **Protect the victim.** In account takeover and stolen-card cases, the account holder or cardholder is the priority.

## Intake

Cases enter TS-REVIEW from:

1. Agents routing tickets with a `risk-hold` tag (see [Risk Flag Reference](risk-flag-reference.md)).
2. Automated rules creating a case directly (for example, RF-04 promotion abuse clusters).
3. Academic Operations referring identity mismatches from proctoring (RF-05).
4. Learners reporting suspected sharing or impersonation by others.
5. Finance Operations referring chargebacks marked as unauthorised.

Each case is triaged within **1 business day** and assigned a type.

## Review by case type

### Refund requested on a flagged profile (usually RF-01)

1. Review the refund history: which courses, how much was consumed before each refund, and time between purchase and refund.
2. Look for patterns suggesting content harvesting – for example, repeatedly buying courses, downloading Resource Packs and refunding within the window.
3. Decide:
   - **Genuine** (for example, two unrelated refunds for clear reasons): clear the flag and return the ticket to the agent to process normally.
   - **Pattern of abuse:** approve the current in-policy refund (learners remain entitled to it under the policy) but add a **refund restriction** to the account, which makes future change-of-mind refunds require Trust & Safety approval. The learner is told, in writing, that future refund requests will be reviewed individually.

### Account sharing (RF-03)

1. Review sign-in cities, device list, overlapping streams and any live-session attendance from multiple locations at the same time.
2. Distinguish a travelling learner (sequential locations) from simultaneous use (overlapping sessions in different cities).
3. Apply the public consequences in [Account Sharing and Device Limits](../account/account-sharing-and-device-limits.md): first occurrence – warning, sign-out and password reset; second – 7-day suspension; third – termination.

### Account takeover

1. Sign out all sessions and force a password reset (agents do this at intake).
2. Check for changes made by the attacker: email or phone changes, new devices, purchases with saved cards, refund requests redirected to credits.
3. Reverse unauthorised changes. Refund unauthorised purchases to the original payment method as always-apply refunds.
4. Require 2FA setup before the account is fully restored.
5. Target: account restored within **2 business days** of identity verification.

### Promotion abuse (RF-04)

1. Identify the cluster of linked accounts and the coupons or referral rewards redeemed.
2. Cancel unissued referral rewards and remove unused promotional credits from the cluster.
3. For paid orders using misused coupons, the [Coupon Rules](../promotions/coupon-rules.md) allow cancellation and refund at the paid amount. Use this only for clear, deliberate abuse; for borderline cases, let the orders stand and block future redemptions.

### Payment fraud (RF-06, unauthorised chargebacks)

1. Suspend the account if purchases were made with a card reported stolen.
2. Refund any undisputed captures to the original card to limit harm to the cardholder.
3. Coordinate with Finance Operations on the chargeback evidence.
4. Terminate accounts created solely to use stolen payment methods.

### Identity mismatch in exams (RF-05)

Trust & Safety reviews jointly with Academic Operations under the [Academic Integrity Policy](../policies/academic-integrity-policy.md). Impersonation, if confirmed, leads to removal from the course without refund and suspension.

## Decisions and communication

- Decisions are recorded in the case with the evidence relied on and the rule applied.
- Trust & Safety sends the outcome email to the learner. Agents who receive follow-up questions should point to the email and route any appeal to TS-REVIEW.
- Appeals follow [Account Suspension and Appeals](../account/account-suspension-and-appeals.md): within 14 calendar days, decided within 5 business days, by an analyst who didn't make the original decision.

## Timelines

| Stage | Target |
|---|---|
| Triage | 1 business day |
| Decision (standard) | 5 business days from intake |
| Account takeover restoration | 2 business days from identity verification |
| Appeal decision | 5 business days |

## Record keeping

Case notes, evidence and decisions are kept for 3 years, in line with the retention of support conversations. Evidence containing ID documents is redacted after the decision; see [PII Handling Guidelines](pii-handling-guidelines.md).

## Worked examples

**Travelling learner (RF-03 cleared).** A learner's sign-ins came from Bengaluru, Pune, Delhi and Jaipur over six days. The sessions were sequential, with travel-compatible gaps, on the same two devices, and no overlapping streams. The analyst clears the flag and records "sequential travel pattern" as the reason.

**Shared account (RF-03 confirmed).** Overlapping streams from Chennai and Kolkata occurred on eight evenings in two weeks, from four different devices after repeated device removals. This is the first confirmed occurrence, so the account receives a warning, a forced sign-out and a password reset.

**Coupon cluster (RF-04).** Five new accounts, all created within a day from the same device, each used WELCOME10 on SQL-101 with the same UPI handle. Unused first-purchase coupons on the cluster are blocked. The paid orders are allowed to stand because the amount is small and the learners appear to be members of one household, but future first-purchase coupons are blocked for that device and payment handle.

## Quality checks

A second analyst reviews every termination and every decision that restricts future refunds before the learner is notified. Each month Trust & Safety samples cleared flags to check that genuine abuse is not being missed.

Analysts who were involved in handling the original support ticket do not review the same learner's appeal.

## Communication templates

Trust & Safety uses its own outcome templates, which state the decision, the published rule it is based on and the appeal route. They never list the individual signals that were reviewed, the thresholds used by automated flags or the names of other accounts in a cluster, because that information would help people avoid detection.
