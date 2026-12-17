---
document_id: LH-INT-011
title: Exam Incident Review Procedure
category: internal
doc_type: sop
audience: support_agent
access_level: internal
version: "2.1"
status: current
effective_date: 2026-06-01
owner: Academic Operations
---

# Exam Incident Review Procedure

**Audience:** Internal Support Agents and Academic Operations
**Access:** Internal

## Purpose

This procedure covers what happens after a learner reports a problem with a final assessment: disconnections, crashes, check-in failures, emergency no-shows and disputes about warnings. Support Agents handle intake; Academic Operations makes the decision. The public rules are in [Exam Technical Interruptions](../exams/exam-technical-interruptions.md) and the [Examination Rules](../exams/examination-rules.md), version 2.1.

## Intake (Support Agents)

### During an exam (Exam Help chat)

- For check-in problems, use the Exam Help troubleshooting flow: extension detected, blocked applications closed (LH-E615), camera and microphone permissions, browser version.
- If the learner is disconnected, tell them to reopen the exam and select **Resume**. The timer is paused while they're disconnected, up to 15 minutes in total.
- If several learners report the same problem within 15 minutes, declare a P1 and page ENG-ONCALL. Proctored-exam outages always take priority.
- Don't discuss exam content, and don't tell a learner whether their attempt will count.

### After an exam

Learners submit an Exam Incident Report from My Learning, which creates a ticket in the ACAD-OPS queue automatically. If a learner contacts you instead:

1. Check whether a report already exists in Helm. If not, ask them to submit it – it must be submitted within **24 hours** of the exam.
2. If the 24 hours have nearly passed and the learner can't access the form, create the report on their behalf using the "Incident on behalf" template. The time you create it is used as the report time.
3. Send macro M-EXM-01, which confirms receipt and the decision timeline of 3 business days.

### Emergency no-shows

For a learner who missed a slot because of a medical or similar emergency with less than 12 hours' notice, collect the supporting document via the secure upload link within **48 hours** of the slot and route to ACAD-OPS with the tag `noshow-emergency`.

## Review (Academic Operations)

### Evidence

Open the attempt in Proctor Console and review:

- disconnection events with timestamps and cumulative disconnected time;
- client-side error logs (browser crash, extension crash, OS restart);
- proctoring flags and warnings, with video around each;
- the status page and ENG incident log for the same time window.

### Decision table

| Finding | Decision |
|---|---|
| Fault on LearnHub or the proctoring service side (server errors, incident open at the time) | Void; rebook allowed immediately without the 48-hour wait |
| Learner-side problem, reported within 24 hours, logs confirm; learner has not used the goodwill void in this course | Void; set `exam_goodwill_used = true` for the course in Helm |
| Learner-side problem, but `exam_goodwill_used` is already true for this course | Attempt counts |
| Reported after 24 hours | Attempt counts |
| Disconnection coincides with a proctoring flag (second person, phone in view) | Treat as a possible integrity case; open an integrity review under the [Academic Integrity Policy](../policies/academic-integrity-policy.md) |
| Unproctored assessment, learner-side problem | Attempt counts (learner chose when to start) |
| Unproctored assessment, LearnHub fault | Void |
| Emergency no-show with credible documentation | Void the no-show |

The goodwill void is per course, not per cohort: a learner who transferred cohorts keeps the same `exam_goodwill_used` value.

### Warnings and auto-submission disputes

If a learner disputes warnings that led to automatic submission, review each warning's video. If at least one of the three warnings was clearly a false positive (for example, the learner leaned out of frame to plug in a charger that was visible on camera the whole time), void the attempt. Otherwise the attempt stands; any integrity finding is handled separately.

### Timeline and communication

Decisions are sent within **3 business days** of the report. Academic Operations sends the decision email directly and updates the ticket. A voided attempt is removed from the learner's record and its score isn't used.

## After the decision

- Support Agents may explain the decision using the decision email, but can't change it.
- A learner who disagrees can reply once with new information, which goes back to ACAD-OPS. After that, the decision is final; complaints about handling go to [Grievance Redressal](../support/grievance-redressal.md).
- Paid retake fees are never refunded, but where a voided attempt was a paid retake, the learner gets a free rebooking of that paid retake.

## Reporting

Academic Operations reviews incident trends monthly. Repeated learner-side failures on a particular network or device type are added to the [Known Issues Register](known-issues-register.md) with a workaround.

## Worked examples

**Power cut, first incident.** A learner's AML-301 attempt ended after 22 minutes of disconnection caused by a power cut. They reported it 3 hours later. Proctor Console shows a clean disconnection with no flags; this is the learner's first learner-side incident in AML-301. Decision: void, and set `exam_goodwill_used = true`.

**Wi-Fi drop, second incident.** The same learner's next attempt ends after a 20-minute Wi-Fi outage. The flag is already true for AML-301, so the attempt counts. The decision email explains that the one-time allowance for learner-side problems has already been used.

**Platform incident.** Fourteen learners lost connection at 11:05 on a Sunday. ENG-ONCALL confirms a proctoring-service fault between 11:02 and 11:31. All fourteen attempts are voided without using the goodwill allowance, and rebooking is opened without the 48-hour wait.

**Second person in frame.** A learner reports a disconnection, but the recording shows another person entering the room 40 seconds before the connection dropped. The case goes to the integrity queue rather than the technical-incident decision table.

## Checklist before sending a decision

- The report was received within 24 hours (or the on-behalf report time is recorded).
- The cumulative disconnected time and the cause are noted.
- The status page and ENG incident log for the period were checked.
- The `exam_goodwill_used` field was read before deciding and updated if a learner-side void was granted.
- For voids, the rebooking restriction is lifted where applicable.

## What agents can tell learners before a decision

Agents may explain the process and the 3-business-day timeline, and may confirm that a report was received and when. Agents must not say whether an attempt will be voided, mention the one-time allowance for learner-side problems, or describe what the proctoring logs show.

## Data handling

Proctoring recordings viewed during a review stay in Proctor Console; never download them or attach clips to Helm tickets. If a learner asks for a copy of their recording, route the request through the data-request process within the 90-day retention period described in the public privacy page, with V2 verification.
