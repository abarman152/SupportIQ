---
document_id: LH-TEC-002
title: Video Playback Troubleshooting
category: technical
doc_type: troubleshooting
audience: learner
access_level: public
version: "2.2"
status: current
effective_date: 2026-05-01
owner: Engineering
---

# Video Playback Troubleshooting

This guide covers problems with recorded lessons and live-session recordings on the web and in the mobile app. For problems during a live class, see [Live Class Troubleshooting](live-class-troubleshooting.md).

Before anything else, check [Service Status and Outages](service-status-and-outages.md). If there is an ongoing incident with video delivery, the fix is on our side and you don't need to troubleshoot.

## Video keeps buffering

1. **Lower the quality.** Select the gear icon in the player and choose 480p or 360p. The default "Auto" setting chooses a quality based on your connection, but a manual setting is more stable on connections that fluctuate.
2. **Check your connection.** HD video needs about 3–5 Mbps. Pause downloads, cloud backups and streaming on other devices using the same Wi-Fi.
3. **Switch networks.** If you're on Wi-Fi, try mobile data, or vice versa. Some public and office networks throttle video.
4. **Download for offline viewing** in the mobile app if your connection is unreliable; see [Offline Downloads](../mobile/offline-downloads.md).

## Black screen or "Video can't be played" (LH-E309)

LearnHub lessons are protected with DRM (digital rights management), which some set-ups block. LH-E309 means the browser couldn't start protected playback. Try these in order:

1. **Update your browser** to the latest version.
2. **Turn on hardware acceleration.** In Chrome and Edge: Settings → System → "Use graphics acceleration when available", then restart the browser.
3. **Disconnect external displays or projectors,** or use a different cable. Some older monitors and HDMI adapters don't support the content protection DRM requires.
4. **Close screen-recording and screen-sharing software.** Protected video won't play while these are active. This includes the screen-share in video-calling apps.
5. **Leave private or incognito mode.** Some browsers restrict DRM in private windows.
6. **In Firefox,** make sure "Play DRM-controlled content" is enabled in Settings → General.
7. **Try another supported browser**, as listed in [System Requirements](system-requirements.md).

On Linux, protected playback works in Chrome and Firefox but not in some Chromium-based browsers without DRM components.

## "Playing on another device" (LH-E221)

You can stream on only one device at a time. If a lesson or recording is playing on another device – including one you forgot to pause – playback stops there when you start here, and vice versa. If you see this message and you are not using another device, someone else may be using your account: change your password and review **Settings → Devices**. See [Account Sharing and Device Limits](../account/account-sharing-and-device-limits.md).

## Audio problems

- **No sound:** check the player's volume and that the browser tab isn't muted (right-click the tab). On mobile, check the phone isn't on silent – some phones mute media in silent mode.
- **Audio out of sync:** reload the page. If it persists, lower the playback quality, which reduces decoding load on older computers.
- **Audio too quiet in a specific recording:** report it with the lesson name; some older live-session recordings have been re-mastered on request.

## Captions and transcripts

Captions are available on all recorded lessons. Select **CC** in the player to turn them on. If captions are missing on a new live-session recording, they are usually added within 48 hours of the recording being published. Transcripts can be downloaded from below the player.

## Progress isn't saving

A lesson is marked completed when you've watched at least 80% of it. Skipping ahead doesn't count the skipped portion. Progress is saved every 30 seconds while you watch, so closing the tab right after finishing can lose the last few seconds. If a lesson you fully watched still isn't marked, refresh My Learning, then contact support with the lesson name.

Note that progress also affects refund eligibility; if autoplay marked lessons as completed while you were away, see [Course Consumption Rules](../refunds/course-consumption-rules.md).

## Autoplay

Autoplay starts the next lesson automatically. Turn it off in **Settings → Playback** if you prefer to control when lessons play.

## Playback speed

Speeds from 0.5x to 2x are available from the gear icon. Speed doesn't affect how progress is counted: watching at 2x counts the same as 1x.

## Video plays in the app but not in the browser (or the reverse)

- **App works, browser doesn't:** most likely a browser extension, DRM or display issue – see the LH-E309 steps above.
- **Browser works, app doesn't:** update the app, then clear the app cache (**Profile → Settings → Clear cache**). Reinstalling deletes offline downloads, so try clearing the cache first. See [Mobile App Troubleshooting](../mobile/mobile-app-troubleshooting.md).

## Contacting support

If none of this helps, contact support with:

- the course and lesson name;
- the device, operating system and browser (or app version);
- the error code, if any, and a screenshot;
- the result of the speed test on help.learnhub.example/speedtest.

Channels are listed in [Contacting Support](../support/contacting-support.md).

## Frequently asked questions

**Can I download videos on my laptop?**
No. Downloads are available only in the mobile app, where they are encrypted and played inside the app; see [Offline Downloads](../mobile/offline-downloads.md).

**Why does quality drop in the evening?**
Many networks are busiest between 19:00 and 23:00. The player lowers quality automatically to avoid buffering. Choosing a fixed quality prevents switching but may cause pauses if the connection can't keep up.

**Can I watch on my TV?**
On Android, the app supports casting recorded lessons to compatible TVs. Casting isn't available on iOS or from browsers, and live sessions cannot be cast.

**Does rewatching a lesson count again?**
No. A lesson counts once toward course progress, however many times you watch it.

**Why does a lesson restart from the beginning?**
The player resumes where you left off only when progress was saved. Progress is saved every 30 seconds, so closing the tab straight after pausing can lose your position.

**Why does the video play but the slides in it look blurry?**
The player may have lowered quality to match your connection. Select a higher quality in the gear menu, or download the lesson's slides from the attachments below the player.

**Can I watch lessons on a school or office network?**
Usually, but some networks block video streaming or DRM licence requests. If lessons don't load on a particular network but work on mobile data, share [Network and Firewall Requirements](network-and-firewall-requirements.md) with the network administrator.

**Are subtitles available in Hindi?**
Not currently. Captions and transcripts are in English.
