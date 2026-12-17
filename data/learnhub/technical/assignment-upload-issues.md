---
document_id: LH-TEC-010
title: Assignment Upload Issues
category: technical
doc_type: troubleshooting
audience: learner
access_level: public
version: "1.4"
status: current
effective_date: 2026-01-15
owner: Engineering
---

# Assignment Upload Issues

This article helps when you can't submit a graded assignment. The rules on deadlines and late penalties are in [Assignment Submission and Late Penalties](../exams/assignment-submission-and-late-penalties.md).

**Report problems before the deadline.** Upload problems are only taken into account if they are reported before the deadline with a screenshot that shows the error and your computer's clock.

## File uploads

**"File too large"**
The limit is 50 MB per submission. Remove datasets you didn't change (mentors already have them), clear notebook outputs that contain large images, or compress the folder as a .zip.

**"File type not supported"**
Accepted types are PDF, .ipynb, .docx and .zip. Export slides or spreadsheets to PDF, or include them in a .zip.

**Upload stuck at 0% or fails midway**
- Try another browser or disable extensions.
- Switch to a more stable connection – large uploads often fail on mobile data.
- Rename the file to use only letters, numbers, hyphens and underscores. Some special characters cause failures.

**Uploaded the wrong file**
Upload again before the deadline. The latest submission before the deadline is the one graded.

## LearnHub Labs submissions

**Submit button is greyed out**
The workspace may still be starting or saving. Wait until the status shows **Saved**. If it stays greyed out, reload the workspace. If the workspace won't start (LH-E507), see [LearnHub Labs Coding Environment](learnhub-labs-coding-environment.md).

**My latest changes weren't included**
Submission takes a snapshot of saved files. Wait for **Saved** before selecting Submit, and resubmit before the deadline if needed.

## GitHub repository submissions

- The repository must be public, **or** private with the GitHub user **learnhub-grader** added as a collaborator with read access.
- Paste the full repository URL and the commit ID you want graded. Commits after the deadline aren't considered, even if you submitted the link on time.
- If the grader can't access your repository, your mentor will contact you; you have 48 hours to fix access without penalty.

## Confirming your submission

After a successful submission you see a confirmation message and receive an email with a submission ID. If you didn't get one, your submission may not have gone through – check **My Learning → course → Assignments**, where each assignment shows **Submitted** with a timestamp.

## Frequently asked questions

**Can I submit by email if the upload doesn't work?**
No. Submissions by email aren't accepted, because they can't be timestamped reliably. Report the problem with a screenshot before the deadline instead.

**My submission shows Submitted but my mentor says it's empty.**
The file may have been corrupted during upload. Download your submission from the assignment page to check it, and upload again if the deadline hasn't passed; if it has, contact support with the submission ID from your confirmation email.

**Is there a limit on how many times I can resubmit before the deadline?**
No. You can resubmit as often as you like before the deadline; only the latest submission is graded.

**My GitHub repository is large. Is there a size limit?**
The grader clones only the commit you specify. Repositories over 500 MB may time out; remove large data files and use a link to the dataset instead.
