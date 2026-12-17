---
document_id: LH-CRS-017
title: Cloud Engineering Fundamentals — Detailed Syllabus
category: courses
doc_type: syllabus
audience: learner
access_level: public
version: "1.2"
status: current
effective_date: 2026-01-15
owner: Academic Operations
course_code: CEF-201
---

# Cloud Engineering Fundamentals — Detailed Syllabus

CEF-201 runs for **10 weeks** with two 2-hour live sessions a week (20 sessions). Labs run in temporary cloud sandboxes within your monthly lab-hour allowance; see [Cloud Lab Quotas](../technical/cloud-lab-quotas.md). Instructors and batch times are on the [batch page](cloud-engineering-fundamentals-batches.md).

Graded work consists of **five hands-on labs** (Labs 1–5 below), a **graded infrastructure project** in weeks 9–10 and a proctored final assessment. Ungraded practice labs accompany most sessions.

## Module 1 — Linux, Networking and SSH (Week 1)

- The Linux file system, permissions and processes
- Shell scripting basics: variables, loops and exit codes
- IP addressing, subnets and CIDR notation
- DNS, ports and how a request reaches a server
- SSH keys and secure remote access

## Module 2 — Compute, Storage and Identity (Weeks 2–3)

### Virtual machines and storage

- Launching and sizing virtual machines
- Block, file and object storage, and when to use each
- Snapshots and backups

### Identity and access management

- Users, roles and policies
- The principle of least privilege
- Service identities for applications
- Auditing who did what

**Lab 1** (due end of week 3): deploy a web server on a virtual machine with a least-privilege role and a scheduled backup.

## Module 3 — Containers with Docker (Week 4)

- Images, containers and registries
- Writing efficient Dockerfiles; multi-stage builds
- Container networking and volumes
- Running multi-container applications locally

**Lab 2** (due end of week 4): containerise a three-component application.

## Module 4 — Infrastructure as Code with Terraform (Week 5)

- Declarative infrastructure and state
- Providers, resources, variables and outputs
- Modules and reusable configuration
- Plan, apply and destroy – and reviewing plans safely
- Managing state for a team

**Lab 3** (due end of week 5): provision a network, a virtual machine and a storage bucket with Terraform, using modules.

## Module 5 — CI/CD Pipelines (Week 6)

- Build, test and deploy stages
- Pipeline secrets and environment separation
- Deployment strategies: rolling, blue-green and canary

**Lab 4** (due end of week 6): a pipeline that tests, builds and deploys a container on every merge.

## Module 6 — Kubernetes Fundamentals (Week 7)

- Pods, deployments and services
- Configuration and secrets
- Health checks and self-healing
- Scaling applications
- Debugging failing pods

## Module 7 — Monitoring, Logging and Cost Control (Week 8)

- Metrics, logs and traces
- Alerts that are worth waking up for
- Reading a cloud bill; tagging resources for cost allocation
- Rightsizing and switching off idle resources

**Lab 5** (due end of week 8): add monitoring and a cost dashboard to your Lab 4 deployment, with at least two meaningful alerts.

## Module 8 — Infrastructure Project (Weeks 9–10)

Deploy a three-tier application (web front end, API and database) using everything from the course:

- infrastructure defined in Terraform;
- containers deployed through a CI/CD pipeline;
- monitoring and at least one alert;
- a written architecture note with a monthly cost estimate.

The project is presented to the lead instructor in the final session of week 10. The proctored final assessment (90 minutes) opens at the start of week 10.

## Before you start

If you're new to the terminal, complete the free Linux Command Line Warm-up module in My Learning (about 3 hours) before week 1.
