---
document_id: LH-TEC-003
title: Error Code Reference
category: technical
doc_type: reference
audience: learner
access_level: public
version: "2026.2"
status: current
effective_date: 2026-06-15
owner: Engineering
---

# Error Code Reference

LearnHub shows an error code beginning with **LH-E** when something goes wrong. Search this page for the code you see. Quote the code when you contact support; it helps the team find the cause quickly.

## Account and sign-in (LH-E1xx)

| Code | Message | What it means | What to do |
|---|---|---|---|
| LH-E101 | Session expired | You were signed out for inactivity, a password change or a device change | Sign in again |
| LH-E118 | Account temporarily locked | 5 incorrect password attempts in a row | Wait 15 minutes or reset your password; see [Login and Password Reset](../account/login-and-password-reset.md) |
| LH-E130 | Verification link expired | Email verification links last 24 hours; password reset links last 30 minutes | Request a new link |

## Devices and streaming (LH-E2xx)

| Code | Message | What it means | What to do |
|---|---|---|---|
| LH-E204 | Device limit reached | Already signed in on 3 devices | Remove a device in Settings → Devices; see [Account Sharing and Device Limits](../account/account-sharing-and-device-limits.md) |
| LH-E221 | Playing on another device | Streaming is limited to one device at a time | Stop playback on the other device |

## Video and content (LH-E3xx)

| Code | Message | What it means | What to do |
|---|---|---|---|
| LH-E309 | Video can't be played | Protected (DRM) playback couldn't start | See [Video Playback Troubleshooting](video-playback-troubleshooting.md) |
| LH-E312 | Download expired | An offline download needs to be re-validated online, or your access has ended | Connect to the internet and open the app; see [Offline Downloads](../mobile/offline-downloads.md) |
| LH-E340 | Content not available | The course is outside its access period or access is suspended | Check My Learning; see [Course Access Policy](../enrollment/course-access-policy.md) |

## Payments and promotions (LH-E4xx)

| Code | Message | What it means | What to do |
|---|---|---|---|
| LH-E412 | Payment verification pending | The bank hasn't confirmed the payment yet | Wait up to 30 minutes; don't pay again. See [Pending Payments](../payments/pending-payments.md) |
| LH-E431 | Coupon not applicable | The coupon doesn't apply to this course, order value or account | See [Coupon Not Working](../promotions/coupon-not-working.md) |
| LH-E450 | EMI not available | Order below ₹10,000 or payment in USD | See [EMI Options](../payments/emi-options.md) |

## Service (LH-E5xx)

| Code | Message | What it means | What to do |
|---|---|---|---|
| LH-E503 | Service temporarily unavailable | A LearnHub service is down or under maintenance | Check [Service Status and Outages](service-status-and-outages.md) and try again later |
| LH-E507 | Workspace failed to start | A LearnHub Labs workspace couldn't start | Retry after 2 minutes; see [LearnHub Labs Coding Environment](learnhub-labs-coding-environment.md) |
| LH-E520 | Lab quota exhausted | You've used your monthly cloud lab hours | See [Cloud Lab Quotas](cloud-lab-quotas.md) |

## Exams (LH-E6xx)

| Code | Message | What it means | What to do |
|---|---|---|---|
| LH-E610 | Secure Exam extension not detected | The LearnHub Secure Exam extension is missing or disabled | Install or enable it, then relaunch; see [Proctored Exam Requirements](../exams/proctored-exam-requirements.md) |
| LH-E615 | Blocked application running | A screen-sharing, recording or remote-desktop app is open | Close it fully, including from the system tray |
| LH-E620 | Slot not yet open | Check-in opens 15 minutes before the slot | Wait until check-in opens |

## Codes not listed here

Codes not on this page are internal. Contact support with the code, what you were doing and a screenshot.

## Frequently asked questions

**The same code keeps coming back. What should I do?**
Follow the linked guide once more, then contact support with the code, the time it appeared, your device and browser or app version, and what you were doing. A repeated code often points to a device, network or account setting that support can check.

**Are error codes the same in the app and on the website?**
Yes. The codes and their meanings are the same everywhere.
