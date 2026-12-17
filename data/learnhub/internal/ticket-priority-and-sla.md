---
document_id: LH-INT-002
title: Ticket Priority and SLA
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "3.1"
status: current
effective_date: 2026-04-01
owner: Support Operations
---

# Ticket Priority and SLA

**Audience:** Internal Support Agents
**Access:** Internal

Every ticket in Helm has a priority from P1 to P4. Helm suggests a priority from the category the learner chose, but the agent who first touches the ticket must confirm or change it.

## Priority definitions

| Priority | Definition | Examples |
|---|---|---|
| P1 – Critical | Many learners affected, or a security or safety risk | Platform-wide outage; proctored exam service failing for multiple learners; suspected data breach; threats of violence; 10 or more similar payment tickets within 1 hour |
| P2 – High | One learner blocked from something time-critical, or money taken without service | Exam or live session within the next 24 hours that the learner can't access; payment captured but not enrolled for more than 2 hours; suspected account takeover; assignment deadline within 24 hours with a platform error |
| P3 – Normal | Standard requests with no imminent deadline | Refund requests; certificate questions; access problems; transfers and batch changes; EMI questions |
| P4 – Low | General questions and non-urgent changes | Invoice corrections; feedback; profile questions; how-to questions |

## Response and resolution targets

All targets are in business hours or business days unless stated.

| Priority | First response | Resolution or next update |
|---|---|---|
| P1 | 30 minutes, any day (on-call) | Updates every 2 hours until resolved |
| P2 | 2 business hours | Resolution within 1 business day |
| P3 | 1 business day | Resolution within 3 business days |
| P4 | 1 business day | Resolution within 5 business days |

The public Help Centre promises a first response to emails and tickets within 1 business day. P3 and P4 targets are set to meet that promise, so never let a P4 ticket go longer than 1 business day without a first response.

Chat has a separate target: 80% of chats answered within 2 minutes during chat hours.

## Tickets that wait on other teams

When a ticket is routed to Finance Operations, Academic Operations, Trust & Safety or Engineering, set it to **On hold**. The SLA clock pauses for the specialist team's own targets:

| Team | Target |
|---|---|
| Finance Operations (FIN-OPS queue) | 2 business days |
| Academic Operations (ACAD-OPS queue) | 3 business days; exam incidents 3 business days from the report |
| Trust & Safety (TS-REVIEW queue) | 5 business days |
| Engineering on-call (ENG-ONCALL) | P1: 30 minutes; otherwise per incident |

If a specialist team misses its target, the owning agent sends the learner an update and pings the team's lead in the queue channel.

## Changing priority

Raise priority if circumstances change – for example, a P3 access problem becomes P2 when the learner's exam slot is the next morning. Never lower a P1 without a Support Lead's agreement.

## Declaring a P1

1. Tag the ticket `p1-incident` and page the Support Lead on shift.
2. The Support Lead opens an incident with ENG-ONCALL if the cause is technical.
3. Link all similar tickets to the parent ticket and use the incident macro so learners get consistent updates.
4. After the incident, the Support Lead adds an entry to the [Known Issues Register](known-issues-register.md) if a workaround exists.

Related: [Support Escalation Matrix](support-escalation-matrix.md), [Support Agent Handbook](support-agent-handbook.md).

## Examples of priority decisions

| Ticket | Priority | Why |
|---|---|---|
| "My proctored exam starts in 3 hours and the extension won't install" | P2 | Single learner, time-critical |
| Twelve learners report LH-E503 within 20 minutes | P1 | Many learners affected |
| "Refund requested 2 days ago, still Under review" | P3 | Within the 2-business-day decision window; check and update |
| "Please add my company GSTIN to last week's invoice" | P4 | Non-urgent, but same-month deadline – do it before month end |
| "Someone changed my email and I can't sign in" | P2 | Suspected account takeover |
