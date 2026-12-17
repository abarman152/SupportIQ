---
document_id: LH-INT-014
title: Account Verification for Agents
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "2.2"
status: current
effective_date: 2026-03-01
owner: Trust & Safety
---

# Account Verification for Agents

**Audience:** Internal Support Agents
**Access:** Internal

Before discussing or changing anything on an account, confirm you're talking to the account holder. The level of verification depends on the channel and the risk of the request.

## Verification levels

| Level | Required for | How |
|---|---|---|
| **V0 – Authenticated** | General account questions, order status, troubleshooting | The learner is chatting while signed in (web or app). Helm shows a green "Authenticated session" badge. |
| **V1 – Knowledge check** | Same as V0, when the learner contacts us by email or from an unauthenticated chat | The learner writes from the registered email address **and** correctly gives two of: an order ID; the amount and date of their most recent order; the last 4 digits of the card or the UPI handle used; the registered mobile number |
| **V2 – Step-up** | Changing email or phone; removing devices beyond self-service; purchase transfers; refunds to be sent by bank transfer; releasing a proctoring recording | V1 **plus** an OTP sent by Helm to the registered email or phone, read back by the learner |
| **V3 – Identity document** | Account recovery when the learner has lost access to both email and phone; lost 2FA with no backup codes | Government photo ID matching the legal name, plus a selfie holding the ID, uploaded through the secure link. Reviewed by a second agent. |

## Rules

- **OTPs:** only read back OTPs that Helm itself sent for verification. Never ask for an OTP the learner received for sign-in, payment or anything else.
- **Never ask for** passwords, full card numbers, CVV, UPI PIN or full Aadhaar numbers.
- **One failed attempt is fine; two is a stop.** If a learner fails V1 twice, don't proceed. Offer to continue once they sign in or write from the registered email.
- **Parents and guardians:** for learners aged 16–17, the consenting parent or guardian may discuss payments and refunds after V1 using the learner's details. For learners 18 and over, third parties (including parents and employers) need the learner present in the conversation.
- **Urgency is not a reason to skip verification.** Account takeovers often come with pressure ("my exam is in an hour"). Follow the steps and escalate if needed.

## V3 recovery

1. Send the secure upload link from Helm.
2. Check the ID name matches the profile legal name and the selfie matches the ID.
3. A second agent reviews and approves in Helm.
4. Update the email or phone, sign out all sessions and require a password reset.
5. Redact the ID and selfie after approval; see [PII Handling Guidelines](pii-handling-guidelines.md).

Target: **3 business days**, as published in [Changing Your Email or Phone Number](../account/changing-email-or-phone.md) and [Two-Factor Authentication](../account/two-factor-authentication.md).

## Red flags

Stop and route to TS-REVIEW if the person asks to change the email and add a new payment method in the same conversation, the ID looks edited, the selfie doesn't match, or a different person has recently contacted us about the same account.

## Examples

- **Chat, signed in, asks about a refund status.** V0 is enough: the session is authenticated.
- **Email from the registered address asking to remove a device.** A removal beyond self-service needs V2: complete the knowledge check, then send a Helm OTP.
- **Email from a new address saying "I lost access to my old email, please change it".** The request can't be handled at V1 because the email isn't registered. Start V3.
- **A parent calls through a callback booking about a 19-year-old learner's refund.** The learner is over 18, so the parent can't be served unless the learner joins the call and passes verification.
