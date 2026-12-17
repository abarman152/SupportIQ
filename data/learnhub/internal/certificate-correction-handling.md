---
document_id: LH-INT-012
title: Certificate Correction Handling
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "2.0"
status: current
effective_date: 2026-08-01
owner: Academic Operations
---

# Certificate Correction Handling

**Audience:** Internal Support Agents
**Access:** Internal

Learners request corrections from **Achievements → Request correction**, which creates a ticket tagged `cert-correction`. The public rules are in [Certificate Correction](../certificates/certificate-correction.md).

## Step 1: Classify the request

| Request | Handled by | Fee |
|---|---|---|
| Spelling fix, missing middle name or surname, name order | L1 agent | Free if first correction within 30 days of issue; otherwise ₹299 |
| Error caused by LearnHub (wrong dates, wrong course name, name typed wrongly by our system) | L1 agent | Always free |
| Legal name change (marriage, gazette notification, court order) | ACAD-OPS | Free within 30 days of issue if first correction; otherwise ₹299 |
| Request to use a different person's name, nickname, title or add a grade | Decline | – |

Check the fee status in Helm's certificate panel, which shows the issue date and any previous corrections. The payment step in the form charges the fee automatically; if the learner was charged wrongly, refund the ₹299 in Ledger with reason code CERT-FEE.

## Step 2: Verify the name

1. Open the ID document from the secure upload. It must be a government photo ID from the accepted list in [ID Verification for Exams](../exams/id-verification-for-exams.md).
2. The requested name must match the ID exactly, except for capitalisation.
3. Compare the ID photo with the exam check-in photo in Proctor Console for cohort programs. If they appear to be different people, stop and route to TS-REVIEW (possible RF-05).
4. For legal name changes, check the supporting document shows both the old and new names.

## Step 3: Apply the correction

1. In Access Manager, open **Credentials → Edit name**, enter the verified name and the ticket number.
2. The certificate PDF is regenerated with the **same certificate ID**. The verification page updates within 1 hour.
3. The learner's profile legal name updates automatically, and stays locked.
4. For the Data Science Career Track, also select **Reprint** to send a corrected printed copy. The fulfilment vendor ships within 21 days to the profile shipping address in India.

## Step 4: Close

- Redact the ID document in Helm (**Attachment → Redact**) as soon as the correction is done; see [PII Handling Guidelines](pii-handling-guidelines.md).
- Send macro M-CRT-01 with the link to the updated certificate.
- Disposition RES-FIXED.

Target turnaround: **5 business days** from a complete request.

## Common situations

- **Learner wants the name changed on all their certificates:** each certificate is a separate correction, but one ID verification covers all. Only the first correction within 30 days of *each* certificate's issue date is free.
- **Name on ID has initials only (for example, "R. Sharma"):** accept the full name only if the learner provides another accepted ID showing it.
- **Learner wants to change the name before any certificate is issued:** no correction is needed – they can edit the legal name in Settings themselves.

## Quality checks before closing

- The corrected name matches the ID exactly.
- The certificate ID is unchanged and the verification page shows the new name.
- The fee was charged only if the rules require it.
- The ID document is redacted.

- The learner has been told the turnaround and the result.
