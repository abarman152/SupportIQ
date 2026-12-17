---
document_id: LH-INT-019
title: Cohort Cancellation Runbook
category: internal
doc_type: runbook
audience: support_agent
access_level: internal
version: "1.3"
status: current
effective_date: 2026-01-01
owner: Academic Operations
---

# Cohort Cancellation Runbook

**Audience:** Internal Support Agents and Academic Operations
**Access:** Internal

This runbook describes how a cohort is cancelled or postponed and how Support handles the learner contacts that follow. Learners' options are published in [Course Cancellation by LearnHub](../enrollment/course-cancellation-by-learnhub.md); this runbook must stay consistent with that page.

## Decision

- **Minimum size:** a cohort needs at least **30 enrolled learners across both batches**.
- **Checkpoint:** Academic Operations checks enrollment **10 days before** the start date. If the cohort is below 30, the Head of Academic Operations decides whether to cancel, postpone (by up to 14 days) or run it anyway.
- A cohort with a strong waitlist in the other batch may be merged into one batch instead of being cancelled. A batch merge is not a cancellation; affected learners are treated as having had a free batch change.
- Instructor emergencies or platform incidents can trigger a cancellation or postponement at shorter notice.

## Notification (Academic Operations)

1. Send the bulk notification (M-ENR-04) by email, push notification and My Learning banner at least **5 calendar days** before the original start date.
2. Create a Helm view listing all affected learners, with tag `cohort-cancel-<course>-<start date>` (for example, `cohort-cancel-GAI-401-2026-10-12`).
3. Brief the Support team with the reason (in general terms), the next cohort date and any known capacity limits.

## Compensation

| Situation | Compensation |
|---|---|
| Learner chooses the free move to the next cohort | ₹1,000 LearnHub Credits |
| Notice given less than 5 days before the start | An additional ₹1,000 LearnHub Credits, whatever option the learner chooses |

Credits are issued in bulk by Finance Operations in Ledger with reason code CXL-COMP. They don't count toward goodwill limits.

## Handling learner contacts (Support Agents)

Learners have **14 days** from the notice to choose:

1. **Full refund** – process in Ledger with reason code CXL-REF. Always-apply exception; no amount limit for L1. Final-sale and EMI orders included (EMI refunds go to the lender).
2. **Free move to the next cohort** – process in Access Manager as a transfer with reason CXL-MOVE. It does **not** use the learner's one cohort transfer.
3. **Switch to a different course** – process as a switch with reason CXL-SWITCH. Unlike an ordinary switch, a lower-priced course's difference is **refunded to the original payment method**, not given as credits.

If the learner doesn't respond within 14 days, Access Manager moves them to the next cohort automatically on day 15 and issues the ₹1,000 credits.

## Postponements

- Postponed by up to 14 days: learners stay enrolled; access periods extend automatically. Learners who can't attend the new dates can ask within **7 days** of the notice for a full refund or a free move.
- Postponed by more than 14 days: treat as a cancellation.

## Career track learners

When the AML-301 cohort reserved for DSC-900 learners is cancelled, those learners are moved to the next AML-301 cohort and their 24-month access is extended by the delay. If they ask for a refund instead, calculate the unused portion using the component shares in [Cohort Program Refunds](../refunds/cohort-program-refunds.md) and escalate to a Support Lead if the amount exceeds ₹25,000.

## After the window closes

Academic Operations reviews the tagged tickets to confirm every learner has an outcome and closes the Helm view.

## Timeline at a glance

| When | Who | What |
|---|---|---|
| Start date minus 10 days | Academic Operations | Enrollment checkpoint; decision to run, merge, postpone or cancel |
| Start date minus 9 to 6 days | Academic Operations | Prepare notification and Helm view; brief Support |
| At least 5 days before start | Academic Operations | Send M-ENR-04 to all affected learners |
| Notice day to day 14 | Support Agents | Process learner choices (refund, move, switch) |
| Day 15 after notice | Access Manager (automatic) | Move non-responders to the next cohort; issue ₹1,000 credits |
| Day 16 onward | Academic Operations | Audit the Helm view and close it |

## Worked examples

**Standard cancellation.** A CEF-201 cohort had 22 learners at the 10-day checkpoint and was cancelled with 8 days' notice. A learner who chooses the next cohort receives ₹1,000 in credits. A learner who chooses a refund receives the full amount paid, and no credits, because the notice was more than 5 days.

**Short-notice cancellation.** An instructor emergency forced the cancellation of a GAI-401 cohort 3 days before its start. Every affected learner receives ₹1,000 for short notice. Those who move to the next cohort receive another ₹1,000, for a total of ₹2,000 in credits.

**Switch to a cheaper course.** A learner in a cancelled AML-301 cohort (₹24,999 paid) switches to DSA-201 (₹14,999). The ₹10,000 difference is refunded to the original payment method with reason CXL-SWITCH, not given as credits.

**EMI learner chooses a refund.** The refund goes to FlexiPay or the card issuer through Ledger as usual. Tell the learner to keep paying instalments until the lender confirms closure; see [EMI Lender Coordination](emi-lender-coordination.md).

## Common mistakes

- Processing a cancellation move as an ordinary transfer (it would wrongly use up the learner's one transfer and may charge a fee).
- Giving the price difference for a switch as credits instead of refunding it.
- Forgetting the short-notice ₹1,000 for learners who chose a refund.
- Telling learners the cohort was cancelled because of "low demand" – use the wording in the notification.

## Frequently asked questions from agents

**A learner wants to wait and decide after the 14 days.** The automatic move on day 15 is final for the cancellation options. After that, the learner has an ordinary enrollment in the new cohort and the normal refund, transfer and switch rules apply, counted from the new cohort's dates.

**A learner already used their one cohort transfer before the cancellation.** It doesn't matter; the cancellation move is separate and always available.

**The next cohort is full.** Academic Operations reserves seats for affected learners before the notice is sent, so the next cohort can't fill up before they choose.

**A learner in the cancelled cohort had already bought a paid access extension or retake.** Those purchases weren't affected by the cancellation and follow their normal rules. If the learner chooses a full refund of the cohort, raise any related add-on purchases with Finance Operations, which reviews them case by case.

**Can we tell learners how many people enrolled?** No. Use the reason in the notification and don't share enrollment numbers.
