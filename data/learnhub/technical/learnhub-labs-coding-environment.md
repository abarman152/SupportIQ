---
document_id: LH-TEC-005
title: LearnHub Labs Coding Environment
category: technical
doc_type: help_article
audience: learner
access_level: public
version: "2.1"
status: current
effective_date: 2026-03-01
owner: Engineering
---

# LearnHub Labs Coding Environment

LearnHub Labs is the in-browser environment where you write and run code for exercises, assignments and projects. It opens directly from lessons – there's nothing to install.

## What it includes

- **Editors:** a code editor with syntax highlighting and a Jupyter-style notebook interface.
- **Languages:** Python, SQL (PostgreSQL), JavaScript and Node.js, Java and C++.
- **Pre-installed tools:** common data and ML libraries (pandas, NumPy, scikit-learn, PyTorch), Git, Docker (in CEF-201 and FSW-301 workspaces) and a terminal.
- **Datasets:** course datasets are pre-loaded in the `/data` folder of each workspace.

## Workspaces

Each course gives you a personal **workspace** – a small cloud computer with its own files.

- **Storage:** 5 GB per workspace.
- **Autosave:** files are saved every 30 seconds and when you run code.
- **Idle timeout:** after 30 minutes without activity, the workspace pauses. Your files are kept, but running programs and notebook variables are cleared. Re-open the workspace to resume.
- **Installing packages:** you can install Python packages with `pip install`. Installed packages persist in your workspace.
- **Internet access:** outgoing access from workspaces is limited to package repositories and GitHub. Other websites and APIs are blocked, except where a course allows specific services.

## GPU workspaces

AML-301 (neural network modules) and GAI-401 provide GPU workspaces:

- each GPU session can run for up to **2 hours**, then must be restarted;
- each learner has **20 GPU hours per month** during the cohort.

GPU hours are separate from the cloud lab hours used in CEF-201, which are described in [Cloud Lab Quotas](cloud-lab-quotas.md). GAI-401 also includes a monthly model-API allowance; see [Generative AI Engineering](../courses/generative-ai-engineering.md).

## Submitting from Labs

For coding assignments, use the **Submit** button in the workspace. Submission takes a snapshot of your files at that moment. See [Assignment Submission and Late Penalties](../exams/assignment-submission-and-late-penalties.md).

## Saving your work

- Use **Workspace menu → Export as ZIP** to download all your files.
- You can connect your GitHub account under **Workspace menu → Git** and push your code to your own repositories.
- When your course access ends, workspaces become read-only for 30 days and are then locked. Export anything you want to keep before then; see the [Course Access Policy](../enrollment/course-access-policy.md).

## Problems starting a workspace (LH-E507)

1. Wait 2 minutes and try again – workspaces occasionally take longer to start at busy times, such as just before an assignment deadline.
2. Check [Service Status and Outages](service-status-and-outages.md).
3. If a workspace repeatedly fails, use **Workspace menu → Reset environment**. This reinstalls the default tools but keeps your files.

If you can't submit an assignment because Labs is unavailable, take a screenshot showing the error and the time, and report it before the deadline; see [Assignment Upload Issues](assignment-upload-issues.md).

## Frequently asked questions

**Can I use VS Code or my own editor?**
You can write code locally and push it to GitHub, then pull it into your workspace. Graded Labs submissions must be made from the workspace.

**Is my workspace private?**
Yes. Other learners can't see your workspace. Mentors can view a snapshot of your submitted work, not your live workspace.

**How much storage do I have?**
5 GB per workspace. If you run out, delete large output files or datasets you created; course datasets in `/data` don't count toward your storage.
