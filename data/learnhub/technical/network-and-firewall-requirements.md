---
document_id: LH-TEC-011
title: Network and Firewall Requirements
category: technical
doc_type: reference
audience: learner
access_level: public
version: "1.1"
status: current
effective_date: 2026-02-01
owner: Engineering
---

# Network and Firewall Requirements

Office, college, hostel and public Wi-Fi networks sometimes block parts of LearnHub. Share this page with your IT team if videos, live sessions, labs or proctored exams don't work on a particular network but work elsewhere.

## Domains to allow

- `*.learnhub.example` – website, video delivery and APIs
- `live.learnhub.example` – LearnHub Live classrooms
- `labs.learnhub.example` – LearnHub Labs workspaces
- `exam.learnhub.example` – proctored exam service
- `verify.learnhub.example` – certificate verification

## Ports and protocols

| Service | Required |
|---|---|
| Website, video, labs | TCP 443 (HTTPS) |
| Live sessions (media) | UDP 3478 and UDP 10000–20000 recommended; falls back to TCP 443 if UDP is blocked |
| Proctored exams | TCP 443 and WebSocket connections to exam.learnhub.example |

When UDP is blocked, live sessions still work over TCP 443, but audio and video quality may be lower and delay higher.

## VPNs and proxies

- Corporate VPNs often route video through distant servers and slow it down. If allowed, disconnect the VPN while learning.
- Proctored exams may not start through a VPN or proxy that inspects encrypted traffic. Use a home or mobile connection for exams.
- Sign-ins through VPNs appear to come from different cities, which can trigger security checks; see [Account Sharing and Device Limits](../account/account-sharing-and-device-limits.md).

## Content filters

Some filtering software categorises LearnHub as "streaming" and blocks it. Ask your IT team to categorise the domains above as "education".
