---
document_id: LH-PAY-004
title: Payment Failure Troubleshooting
category: payments
doc_type: troubleshooting
audience: learner
access_level: public
version: "2.3"
status: current
effective_date: 2026-06-15
owner: Finance Operations
---

# Payment Failure Troubleshooting

If your payment didn't go through at checkout, this guide helps you work out why and what to try next. Most payment failures are caused by the bank or the payment app, not by LearnHub, and most can be fixed by trying again with a small change.

## First: was money actually taken?

Before retrying, check your bank or UPI app.

- **No money debited:** the payment failed cleanly. Continue with this guide and retry.
- **Money debited, order shows Failed:** your bank will reverse the amount automatically; do not pay again unless you want to buy right away. See [Amount Debited but Order Failed](amount-debited-order-failed.md).
- **Money debited, order shows Payment pending:** wait. See [Pending Payments](pending-payments.md).

Retrying repeatedly in quick succession while a payment is still pending is the most common cause of being charged twice. If you are unsure, wait 30 minutes before trying again.

## Common error messages at checkout

| Message | What it usually means | What to do |
|---|---|---|
| Payment declined by bank | Your bank refused the transaction | Check the reasons below for your method, or call your bank |
| Transaction limit exceeded | The amount is over your UPI or card limit | Use another method, or raise the limit in your bank app |
| Payment session expired | The 30-minute price hold or 5-minute UPI request expired | Start checkout again |
| Authentication failed | Wrong OTP, PIN or bank password | Retry carefully; after several failures banks may block online payments for a few hours |
| Payment verification pending (LH-E412) | PayRail is waiting for the bank to confirm | Wait up to 30 minutes; do not pay again |
| Seat no longer available | The 30-minute seat hold for a cohort expired | Reserve a seat again; see [Cohort Enrollment and Seats](../enrollment/cohort-enrollment-and-seats.md) |

A full list of LearnHub error codes is in the [Error Code Reference](../technical/error-code-reference.md).

## UPI payments

**The collect request never arrived.** Check that the UPI ID was typed correctly, including the handle after the @. Open your UPI app and look under pending requests. Collect requests expire after 5 minutes.

**The UPI app didn't open on my phone.** Make sure the app is installed and updated. If you have several UPI apps, choose a specific one rather than "Other UPI apps". Alternatively, choose the QR code option and scan from another device.

**"Bank server unavailable" or a timeout.** Your bank's UPI service may be down temporarily. Try again after 15–30 minutes, or use a UPI ID linked to a different bank.

**Amount over my UPI limit.** Most banks limit UPI payments, commonly to ₹1,00,000 per transaction, and new UPI users may have a lower limit for the first 24 hours. For larger orders, use a card, net banking or EMI.

## Card payments

**OTP not received.** Wait 2 minutes, then use the **Resend OTP** option on the bank page once. Check that the mobile number registered with your bank is active. Some banks let you authenticate in their app instead.

**Card declined although I have enough balance or limit.** Common reasons:

- online or e-commerce transactions are disabled on the card – enable them in your bank app;
- for international cards, cross-border transactions are disabled;
- the card has expired or been replaced, but the old card is still saved in your LearnHub account – remove it in **Settings → Payment methods** and add the new one;
- the bank's fraud check flagged the payment – approve it in your bank app or call the bank, then retry.

**American Express card not accepted.** Amex is accepted for credit cards only, and some corporate Amex cards block online education purchases. Try another card.

## Net banking

- Complete the payment within your bank's session time, which is usually 5–10 minutes.
- Do not press the browser's back button or refresh while on the bank's page.
- If your bank shows a scheduled maintenance message, use UPI or a card instead.

## EMI

**Card EMI option not shown.** EMI appears only for orders of ₹10,000 or more and only for eligible cards from participating banks. The amount must also be within the available limit on your credit card; EMI purchases block the full order value on your card limit.

**FlexiPay application rejected.** FlexiPay decides eligibility based on its own checks, including a credit check. LearnHub cannot see or change the reason. You can pay in full, use card EMI, or contact FlexiPay directly. See [EMI Options](emi-options.md).

**KYC verification fails.** Make sure the name on your PAN matches the name you enter, and that the mobile number is linked to your Aadhaar if FlexiPay asks for e-KYC.

## Browser and device issues

- Disable browser extensions that block pop-ups or scripts during checkout; some bank pages open in a pop-up.
- Turn off VPNs and proxies. Payments from unusual locations are more likely to be declined by banks.
- Make sure your device's date and time are set automatically. An incorrect clock can break secure connections.
- If checkout doesn't load at all, try another browser or the mobile app, and see [Clearing Browser Cache and Cookies](../technical/browser-cache-and-cookies.md).

## When to contact support

Contact support if:

- the payment failed three or more times with different methods;
- money was debited and not reversed within 7 business days;
- your order shows **Paid** but you are not enrolled after 2 hours;
- you were charged twice.

Include your order ID (LH-ORD-…), the payment ID (PRL-…) if shown, the payment method, the time of the attempt and a screenshot of any error. Never share your full card number, CVV, OTP or UPI PIN. Channels are listed in [Contacting Support](../support/contacting-support.md).

## Frequently asked questions

**Why did my payment fail when the same card worked yesterday?**
Banks apply daily limits and run fraud checks on each transaction separately. A second purchase on the same day, a larger amount or a payment from a new device can be declined even if an earlier one went through.

**Will a failed attempt affect my cohort seat?**
Your seat is held for 30 minutes from the moment you reserve it, whether or not an attempt fails. After that, the seat is released unless a payment is pending.

**I'm paying for a cohort program on EMI and the FlexiPay step keeps timing out. What should I do?**
Complete the FlexiPay steps in one go without switching apps for too long; the application session expires after 15 minutes. If it times out, start checkout again – an application that was not completed does not create a loan or a charge.

**Can I pay part by UPI and part by card?**
No. An order can combine LearnHub Credits with one other method, but not two cards or a card and UPI. See [Payment Terms](payment-terms.md).
