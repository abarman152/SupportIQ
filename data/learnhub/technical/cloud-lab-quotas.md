---
document_id: LH-TEC-006
title: Cloud Lab Quotas
category: technical
doc_type: policy
audience: learner
access_level: public
version: "1.2"
status: current
effective_date: 2026-01-15
owner: Engineering
---

# Cloud Lab Quotas

CEF-201 Cloud Engineering Fundamentals uses temporary **cloud sandboxes** – real cloud accounts that LearnHub creates for you – so you can practise without your own cloud account or credit card. Sandbox usage is measured in **lab hours**.

## Your allowance

- **60 lab hours per calendar month** while your CEF-201 cohort is running.
- Allowances reset at **00:00 IST on the 1st of each month**. Unused hours don't carry over.
- After the cohort ends, the allowance drops to **10 lab hours per month** for the rest of your access period, for revision.

A lab hour is counted for every hour a sandbox exists, whether or not you are actively using it. Sandboxes are deleted automatically after 4 hours of inactivity, but it's best to select **End lab** when you finish.

You can see hours used and remaining in **My Learning → CEF-201 → Lab usage**.

## When you run out (LH-E520)

New sandboxes can't be started until the next reset. Sandboxes already running are stopped.

Each learner can request a **one-time top-up of 20 lab hours per cohort** from their mentor, free of charge. Mentors approve top-ups when a learner has run out because of lab work, not because sandboxes were left running unused.

Lab hours can't be bought.

## Tips to save hours

- Write your Terraform and scripts in your LearnHub Labs workspace, which is always available, and only start a sandbox to run them.
- End labs when you take a break.
- Destroy resources with `terraform destroy` before ending a lab, so the next lab starts quickly.

GPU hours in AML-301 and GAI-401 are a separate allowance; see [LearnHub Labs Coding Environment](learnhub-labs-coding-environment.md).
