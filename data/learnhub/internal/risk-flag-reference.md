---
document_id: LH-INT-008
title: Risk Flag Reference
category: internal
doc_type: reference
audience: support_agent
access_level: internal
version: "2.1"
status: current
effective_date: 2026-06-01
owner: Trust & Safety
---

# Risk Flag Reference

**Audience:** Internal Support Agents
**Access:** Internal

Risk flags are set on learner profiles by automated rules or by Trust & Safety. They appear as orange badges in Helm's learner panel. A flag means "pause and route", not "this learner is a fraudster" – many flags are cleared after review.

## Flags

| Code | Name | Set when | Set by |
|---|---|---|---|
| RF-01 | Refund frequency | 3 or more refunds in 12 months, or 2 or more in 30 days, across any courses | Automated |
| RF-02 | Chargeback | Any chargeback on the account | Automated (PayRail) |
| RF-03 | Account-sharing signals | Sign-ins from 4 or more cities in 7 days; 3 or more device removals via support in 60 days; overlapping streams on 5 or more occasions in 30 days | Automated |
| RF-04 | Promotion abuse | The same payment instrument or device used on 3 or more accounts that redeemed first-purchase coupons or referral rewards | Automated |
| RF-05 | Identity mismatch | Proctoring review finds the person on camera differs from ID or from previous exams | Academic Operations |
| RF-06 | Payment instrument alert | PayRail reports the card or account as linked to reported fraud | Automated (PayRail) |

## What agents must do when a flag is present

1. **Don't approve** refunds (including in-policy ones), exceptions, goodwill credits, free extensions, device removals beyond self-service, or purchase transfers.
2. **Don't disclose** the flag, its code or the reason. Don't say "suspicious", "fraud" or "risk".
3. **Tag** the ticket `risk-hold` and route to **TS-REVIEW** with your notes.
4. **Tell the learner** using macro M-RISK-01, which says the request needs additional review and may take up to 5 business days.
5. **Continue normal help** for anything not affected – for example, troubleshooting video playback or explaining a policy.

Always-apply refunds for **duplicate payments** are the one exception: if PayRail shows two captures on the same order, process the duplicate refund even when RF-01 or RF-04 is present, and add a note for Trust & Safety. Don't process it if RF-02 or RF-06 is present; route instead.

## Clearing flags

Only Trust & Safety can clear a flag. They record the decision in the profile notes. Automated flags can be re-set if the triggering pattern happens again.

## Security takeovers

If a learner reports that someone else is using their account, that isn't a risk flag situation for the learner – treat it as a suspected takeover: sign out all sessions in Access Manager, force a password reset and route to TS-REVIEW as P2. See [Fraud Review Procedure](fraud-review-procedure.md).

## Examples

- A learner with RF-03 asks why videos keep stopping (LH-E221). Help them troubleshoot and suggest changing their password; that's normal help. If they also ask for a third device removal this month, don't process it – route to TS-REVIEW.
- A learner with RF-01 reports a duplicate charge; PayRail shows two captures on one order. Process the duplicate refund and add a note for Trust & Safety.
- A learner with RF-06 reports a duplicate charge. Don't refund; route to TS-REVIEW and FIN-OPS, because the payment instrument itself is under review.

- A learner with no flag asks why their refund "is taking so long" while a colleague has already routed it to TS-REVIEW on another ticket. Check both tickets before replying and use M-RISK-01 wording consistently.
