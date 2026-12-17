---
document_id: LH-MOB-006
title: Mobile App Troubleshooting
category: mobile
doc_type: troubleshooting
audience: learner
access_level: public
version: "2.4"
status: current
effective_date: 2026-05-01
owner: Mobile Engineering
---

# Mobile App Troubleshooting

This guide covers problems specific to the LearnHub Android and iOS apps. Video problems that also happen on the website are covered in [Video Playback Troubleshooting](../technical/video-playback-troubleshooting.md), and sign-in problems in [Login and Password Reset](../account/login-and-password-reset.md).

## Start with the basics

Most app problems are fixed by one of these steps, in this order:

1. **Update the app.** Versions older than 3 months are unsupported and may misbehave before they are blocked.
2. **Force-close and reopen the app.**
3. **Clear the app cache** from **Profile → Settings → Clear cache**. This keeps your sign-in and downloads.
4. **Restart your phone.**
5. **Reinstall the app.** This deletes offline downloads, so try the other steps first.

## The app crashes or freezes

- Update the app and your phone's operating system.
- Check free storage. The app needs at least 500 MB free to run smoothly, more if you have downloads.
- If the crash happens on one particular screen, note the screen and send it to support with your phone model and app version (shown in **Profile → Settings → About**).

## "Update required"

Your app version is no longer supported. Update it from Google Play or the App Store. If the store doesn't show an update, your phone may be below the minimum version (Android 9 or iOS 15); use the website instead.

## Stuck on the loading screen or signed out repeatedly

- Check your connection – switch between Wi-Fi and mobile data.
- If you use a VPN or ad-blocking DNS, turn it off and try again.
- Make sure your phone's date and time are set automatically. A wrong clock breaks secure connections and causes repeated sign-outs.
- If the app says **Session expired (LH-E101)** each time you open it, sign out, clear the cache and sign in again.

## Device limit reached after reinstalling (LH-E204)

Reinstalling on the same phone usually reuses the same device registration, but on some phones – particularly after a factory reset or a new phone – the app registers as a new device. Remove the old entry in **Settings → Devices** on the website. If you've already used your once-every-30-days removal, contact support; see [Account Sharing and Device Limits](../account/account-sharing-and-device-limits.md).

## Downloads fail or won't play

- **Download stuck at 0%:** check that downloads aren't set to Wi-Fi only while you're on mobile data, and that you have enough storage.
- **Download failed midway:** tap it to retry. Large modules are more likely to fail on unstable connections.
- **Download expired (LH-E312):** connect to the internet and open the app so it can re-validate. Downloads need to be checked online every 7 days.
- **Downloads disappeared:** they are deleted when you sign out, remove the device, uninstall the app, or when your course access or Plus subscription ends. See [Offline Downloads](offline-downloads.md).
- **Android SD card:** if the SD card was removed or reformatted, downloads stored on it are lost.

## Progress not syncing

Progress from offline viewing syncs the next time the app is online and open. Keep the app open for a minute after reconnecting. If progress still looks different from the website, pull down to refresh My Learning.

## Live sessions in the app

- Allow camera and microphone permissions when asked. If you denied them, enable them in your phone's settings for LearnHub.
- If audio drops when you switch apps, keep the LearnHub app in the foreground; some phones pause audio for background apps.
- On Android, exclude LearnHub from battery optimisation so the session isn't interrupted.
- Screen sharing isn't available from phones.

See [Live Class Troubleshooting](../technical/live-class-troubleshooting.md) for problems that also occur on computers.

## Notifications missing

See [Mobile Notifications](mobile-notifications.md).

## Purchases in the app

- **Android payment failed:** follow [Payment Failure Troubleshooting](../payments/payment-failure-troubleshooting.md). The UPI app switch on Android sometimes fails if the UPI app is outdated.
- **iOS subscription not showing as active:** select **Profile → Subscription → Restore purchases**. Make sure you are signed in to the same LearnHub account you used to subscribe.
- **Can't find a course to buy on iPhone:** the iOS app only sells LearnHub Plus. Buy courses on the website; see [In-App Purchases on iOS and Android](in-app-purchases-ios-android.md).

## Battery and data usage

Streaming in HD uses roughly 450 MB per hour. To save data, set video quality to Standard in **Profile → Settings → Playback**, and download over Wi-Fi.

## Contacting support from the app

Open **Profile → Help → Chat with us** during chat hours (Monday–Saturday, 09:00–21:00 IST). The app attaches your app version and device model automatically, which speeds up troubleshooting. Outside chat hours, raise a ticket from the same screen. More options are in [Contacting Support](../support/contacting-support.md).

## Frequently asked questions

**Does clearing the cache delete my progress?**
No. Progress is stored on LearnHub's servers. Clearing the cache removes temporary files only; your downloads and sign-in are kept.

**The app uses a lot of storage even after I deleted downloads.**
Deleted downloads are removed immediately, but the app keeps a small cache of thumbnails and recently opened lessons. Use **Clear cache** to reclaim it.

**Can I use the app on a phone and a tablet at the same time?**
Yes, but both count toward your 3-device limit, and only one of them can stream video at a time.

**The app shows a different course progress than the website.**
Pull down to refresh My Learning in the app. If you watched offline, progress syncs only once the app is online and open.

**I changed phones. How do I move my downloads?**
Downloads can't be moved between devices. Sign in on the new phone and download again, then remove the old phone in Settings → Devices.

**The app says my course has expired, but the website shows it as active.**
The app may be showing cached information. Pull down to refresh My Learning; if that doesn't help, sign out and back in. If the website also shows the course as expired, see [Access Extension](../enrollment/access-extension.md).

**Can I use the app on a jailbroken or rooted phone?**
Video playback is blocked on jailbroken and rooted devices because protected content can't be played securely on them. Other features may still work.

## Still not working?

If you've tried the steps above and the problem continues, contact support with your phone model, operating system version, app version and a short screen recording of the problem if possible. Screen recordings of the app are fine to send to support, but video lessons appear black in recordings because they are protected.
