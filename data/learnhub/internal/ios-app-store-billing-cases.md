---
document_id: LH-INT-021
title: iOS App Store Billing Cases
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "1.2"
status: current
effective_date: 2026-04-01
owner: Support Operations
---

# iOS App Store Billing Cases

**Audience:** Internal Support Agents
**Access:** Internal

LearnHub Plus bought in the iOS app is billed by Apple. The public explanation is in [In-App Purchases on iOS and Android](../mobile/in-app-purchases-ios-android.md).

## Identifying an Apple subscription

Helm's subscription panel shows **Billing source: Apple**. Apple subscriptions have an Apple transaction ID but no PayRail payment ID, and Ledger shows them as "External – App Store".

## What we can and can't do

| Request | Can we do it? |
|---|---|
| Refund an Apple charge | No – Apple decides. Direct the learner to request it from Apple. |
| Cancel an Apple subscription | No – the learner cancels in their Apple ID settings. |
| See the learner's Apple payment method or receipts | No |
| Restore Plus access when Apple shows it active but LearnHub doesn't | Yes – ask the learner to use **Restore purchases** in the app; if that fails, escalate to ENG with the Apple transaction ID |
| Issue a GST invoice | No – Apple issues the receipt |

## Double billing (Apple and LearnHub)

If a learner has an active Apple subscription **and** was charged on the web for Plus covering the same period, refund the **web (LearnHub) charge** in full in Ledger with reason code IOS-DBL. This applies regardless of the normal [Plus Subscription Refunds](../refunds/plus-subscription-refunds.md) rules and doesn't need escalation. Then cancel auto-renewal on the web subscription and remind the learner to cancel the Apple one if they want to move to web billing.

## Apple refunds and access

When Apple approves a refund, Apple notifies LearnHub and Plus access ends within a few hours. If a learner says Apple refunded them but they still have access, no action is needed; access ends when the notification arrives.

## Tone

Learners often feel bounced between companies. Explain clearly why Apple handles it, and tell them exactly where to go, rather than just saying "contact Apple".

## Example

A learner subscribed to Plus Monthly in the iOS app in August and then, not realising, subscribed again on the website in September. Helm shows an active Apple subscription and a web charge of ₹999 on 12 September. Refund the web charge in full with IOS-DBL, cancel web auto-renewal and explain that the Apple subscription continues until they cancel it in their Apple ID settings.

## Frequently asked questions

**The learner insists LearnHub charged them, but Helm shows Apple billing.** Ask for the bank statement line: Apple charges appear under Apple's name. If a LearnHub charge also appears, check Ledger for a web subscription.

**Can we give credits because Apple declined a refund?** No. Apple's refund decisions are final for App Store purchases; don't compensate for them.

**The learner wants to move from Apple billing to the website mid-period.** Explain the steps in the public article: cancel with Apple, wait for the Apple period to end, then subscribe on the web. Don't offer credits for the overlap.

**A learner on Android wants to use their iOS subscription.** It works automatically: Plus is linked to the LearnHub account, not the device. If it doesn't show, ask them to use **Restore purchases** once on the iOS device.
