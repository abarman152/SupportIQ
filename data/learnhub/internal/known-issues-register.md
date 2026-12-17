---
document_id: LH-INT-023
title: Known Issues Register
category: internal
doc_type: register
audience: support_agent
access_level: internal
version: "2026.09"
status: current
effective_date: 2026-09-21
owner: Support Operations
---

# Known Issues Register

**Audience:** Internal Support Agents
**Access:** Internal

This register lists product problems that Engineering has confirmed, with the approved workaround and what to tell learners. Check it at the start of every shift. When a ticket matches an issue here, link the ticket to the issue ID in Helm (**Link → Known issue**) so Engineering can see how many learners are affected.

Don't share issue IDs or internal details with learners. Use the "What to tell learners" wording.

## Open issues

### KI-2026-014 – Offline downloads fail on SD cards (some Android devices)

- **Affected:** Android app 5.12 on certain Samsung and Xiaomi devices with downloads set to SD card.
- **Symptom:** downloads reach 100% but won't play; the app shows "Download failed".
- **Workaround:** switch download location to internal storage in **Profile → Settings → Downloads**, delete the failed downloads and download again.
- **Fix:** expected in app version 5.13.
- **What to tell learners:** "We're aware of a problem with downloads saved to SD cards on some Android phones. Switching the download location to internal storage fixes it while we release an update."

### KI-2026-017 – Captions missing on live-session recordings in Safari 16

- **Affected:** Safari 16 on macOS; recordings published after 1 August 2026.
- **Symptom:** the CC button is shown, but no captions appear.
- **Workaround:** use Chrome, Edge or Firefox, or download the transcript below the player.
- **What to tell learners:** "Captions on some recent recordings aren't showing in older versions of Safari. They work in Chrome, Edge and Firefox, and the transcript below the video has the full text."

### KI-2026-019 – Duplicate invoice emails for Plus annual renewals

- **Affected:** Plus Annual renewals charged through UPI Autopay.
- **Symptom:** the learner receives two identical invoice emails. Only **one** charge is made.
- **Workaround:** none needed. Confirm in PayRail that there is a single CAPTURED payment.
- **What to tell learners:** "You've received the invoice twice because of an email issue on our side, but you were charged only once. You can check this in Settings → Subscription → Billing history."
- **Watch out:** don't process a duplicate refund for these tickets without checking PayRail.

### KI-2026-021 – FlexiPay e-mandate registration failing for one bank

- **Affected:** cardless EMI applicants whose repayment account is with one mid-sized bank (name in the Helm issue note).
- **Symptom:** the e-mandate step fails; the loan isn't disbursed; checkout shows "EMI setup incomplete".
- **Workaround:** use a repayment account at a different bank, or choose card EMI or full payment.
- **What to tell learners:** "Some banks are currently having trouble setting up the auto-debit for FlexiPay. Using a different bank account for repayments, or another payment option, will work."

### KI-2026-022 – Certificate PDFs render some accented characters incorrectly

- **Affected:** legal names containing characters with diacritics (for example, "é" or "ñ").
- **Symptom:** the character appears as a box in the PDF. The verification page shows the name correctly.
- **Workaround:** Engineering can regenerate the PDF with a fallback font. Raise an ENG ticket with the certificate ID. This is not a certificate correction – don't charge a fee or change the name.
- **What to tell learners:** "There's a display problem with some characters in our certificate PDFs. We'll regenerate your certificate within 5 business days; your certificate ID and verification link stay the same."

### KI-2026-023 – Attendance split when joining from app and web together

- **Affected:** learners who open a live session on both the mobile app and a browser at the same time.
- **Symptom:** the second connection replaces the first, and attendance time may be split across two records. The learner can end up below 60% on each and be marked absent.
- **Workaround:** Academic Operations merges the records if an attendance dispute is raised. Encourage the learner to use the dispute form; link it to this issue.
- **What to tell learners:** "Joining from two devices at once can split your attendance time. If you were marked absent because of this, please raise an attendance dispute and we'll correct it."

### KI-2026-024 – LearnHub Labs slow to start before DSA-201 deadlines

- **Affected:** DSA-201 learners in the 2 hours before weekly problem-set deadlines.
- **Symptom:** workspaces take 3–5 minutes to start; some show LH-E507.
- **Workaround:** retry after 2 minutes. If a learner can't submit before the deadline because of LH-E507, and they report it before the deadline with a screenshot, their mentor accepts the late submission without penalty.
- **What to tell learners:** "Labs can be slow just before busy deadlines. Please try again in a couple of minutes, and if you can't submit in time, send us a screenshot of the error before the deadline."

## Recently resolved

| ID | Issue | Resolved |
|---|---|---|
| KI-2026-011 | Refund screen showed v2.0 eligibility for some orders placed on 1 August 2026 | 2026-08-04 – affected orders re-evaluated under v3.0 by Finance Operations |
| KI-2026-015 | iOS app 5.11 crashed when opening Achievements | 2026-07-22 – fixed in 5.11.1 |
| KI-2026-018 | Waitlist offer emails delayed by up to 6 hours | 2026-08-19 – learners affected were given a fresh 24-hour offer |

## Adding an issue

Support Leads add issues after Engineering confirms them. Each entry needs: affected users, symptom, workaround, learner-facing wording and a fix estimate if known. Resolved issues move to the table above for 60 days, then are archived.

## How to use this register in replies

1. Search the register by symptom, error code or platform before troubleshooting from scratch.
2. If a ticket matches, link it to the issue, reply with the approved wording and apply the workaround.
3. If the workaround doesn't work for the learner, add an internal note with their device and app version – Engineering uses these notes to confirm the scope.
4. When an issue is resolved, Helm notifies the owners of linked tickets. Follow up with any learner whose ticket is still open, confirm the fix and close with RES-FIXED.

Don't promise fix dates to learners, even when the register shows an estimate.

## Before logging a new issue

Many reports turn out to be local problems. Before asking a Support Lead to add an issue, confirm that at least three learners on different accounts see the same symptom, record their device, browser or app version, and check whether the status page shows an incident for the same period. Include this evidence in the request so Engineering can reproduce it quickly.
