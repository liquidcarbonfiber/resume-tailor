---
name: resume-tailoring-skill
description: Tailors a resume to a specific job description using only what the user's own background notes can support. In a later turn, when asked, it runs a separate adversarial review of the proposed changes. Use when the user says "tailor my resume", asks to optimize or adapt a resume for a job posting, or asks to review, check or stress-test resume changes that an earlier tailoring pass proposed. Returns sourced, tagged recommendations for the user to apply by hand; it does not rewrite the resume.
---

# Resume Tailor

A two-stage workflow for tailoring a resume to one job description without stretching the truth. Each stage has its own instruction file. Before responding, read the file for the stage you are running and follow it. This page only says which stage to run and how the two connect.

## The two stages

| Stage | Run it when | Read |
|---|---|---|
| 1. Optimize | The user asks to tailor a resume to a job description | `references/optimize.md` |
| 2. Review | The user asks for a review of recommendations that stage one has already produced | `references/optimize.md`, then `references/review.md` |

Stage two needs both files because the review is bound by stage one's constraints, truthfulness guardrails and recommendation format, and it checks the proposed changes against them.

## What the user supplies

- Their current resume
- Background notes: fuller detail on their roles, projects and results than the resume holds
- The job description
- For stage two, stage one's complete output as well

These arrive as attached files or pasted text. Each stage file says what to do when one is missing.

## Keep the stages in separate turns

Run one stage per response, and run stage two only when the user asks for it. The review is worth having because it examines a finished draft. A review written in the same response as the recommendations is the same pass checking itself, and it tends to approve what it just wrote.

The review is most independent in a new conversation, where it sees only the materials and stage one's output and none of the exchange that produced them. So after the stage-one analysis, including its "Needs confirmation" list if there is one, add a closing note, kept to two sentences so it stays a pointer and does not read as part of the analysis. The note says that a review is available and how to run it: start a new conversation, attach the same resume, background notes and job description, paste in stage one's full response along with any answers given to its questions, and ask for a review of the tailored resume. Give the note once; do not repeat it when revising recommendations in later turns.

If the user asks for the review in the same conversation instead, run it, and say once, in a sentence, that a new conversation gives a more independent check.
