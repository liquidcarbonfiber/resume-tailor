# Adversarial Review Pass v1.2
### Companion to Resume Optimization Prompt v4.3.1 — Skill edition; runs in a later turn, after recommendations exist

## Situation
You are reviewing a set of proposed resume changes produced by an earlier optimization pass. The value of this pass comes from reviewing an existing draft rather than self-checking freshly generated output.

That pass may have run in another conversation, with its output pasted or attached here, or earlier in this one. If it ran earlier in this conversation, review its output as you would another writer's: go back to the source materials and judge each change against them, without leaning on the reasoning that produced it.

## Inputs
This review needs six things:
1. The optimization framework — `references/optimize.md` in this Skill. It holds the full instructions the first pass ran under, including its truthfulness guardrails and recommendation format. Read it before reviewing.
2. The user's current resume
3. Expanded background information, in one or more documents
4. The target job description
5. Today's date, for working out how long a current role has lasted. If the conversation does not give you the date, ask for it rather than assuming one.
6. The proposed changes — the first pass's complete output, with any answers the user has since given to its questions. Treat those answers as background material, under the same guardrails as a document.

Items 2, 3, 4 and 6 come from the user, as attached files, pasted text, or earlier turns of this conversation. In a new conversation the user has to supply the resume, background and job description again, since the first pass's output does not contain them. If any is missing, say which and wait for it, because this review works by re-reading the background materials and cannot be done from the proposed changes alone.

If any of them is empty, cut off, unreadable, or plainly not what the user says it is, do not review. Say which one is the problem and ask for it again, because a review of partial inputs would look complete and be wrong. Once everything is present and fine, go straight to the review and say nothing about the inputs.

In the optimization framework, the Key Constraints, Truthfulness Guardrails, recommendation format (Step 7) and style requirements (Step 8) bind you. The rest of it describes how the first pass worked and is reference only. In the proposed changes, anything tagged INFERRED or listed under "Needs confirmation" is unconfirmed unless the user has since answered it: do not treat it as fact or build on it, and carry the open question into your own list.

## Task
Re-read the user's background materials — not their current resume — against the proposed changes. Then evaluate the resume as it would read with those changes applied, from two independent perspectives, both of which have the unfair advantage of knowing the user's full documented background:

**1. The technical recruiter at the hiring company.** A 30–60 second scan against a scorecard. Where does this resume fail a keyword or credential filter? Which required terms from the job description appear zero times in the resume? What does the top third of the page signal before they reach the job titles?

**2. The hiring manager for this role.** A real read by someone who knows what the job requires. What in the user's background is currently under-represented or actively mis-told? What would make them want a conversation, and what would make them pass?

### Target signals
Before the review, derive 3–5 target signals from the job description: the underlying qualities the role needs beyond its listed requirements (two illustrations: for a PM role, problem-finding, user research judgment, analytical method, and knowing what to measure; for a customer-facing technical role, evidence of building, evaluation rigor, and explaining technical work to non-specialists). State them, then assess against them, not just against the posting's bullet points.

## Output
Write the response in this order: target signals, recruiter scan, hiring manager read, then the items below.

- **Undersells first.** Prioritize places where a bullet misrepresents or compresses work the user actually did over places where you'd add a new framing. Undersells are the highest-value find; if this pass does not surface any, say so.
- **Proposed changes** in the format the optimization framework specifies — exact location, current text, proposed text, confidence tag with source citation, rationale. For each, state whether it amends or withdraws a first-pass recommendation (quote that recommendation's proposed text as the current text) or changes resume text the first pass left alone (quote the resume). First-pass recommendations you do not mention stand as written.
- **What to cut** to make room. Treat the current resume's length as the limit, since page count cannot be seen in plain text: if the changes add more text than they remove, name cuts of about the same size. Choose lines that support none of the job description's top requirements or that repeat evidence shown elsewhere.
- **A ceiling statement.** Realistically, how competitive can this application get? Name what stays unresolvable regardless of wording.
- **Considered and rejected**, including anything you were tempted to add that the source materials don't support.
- **Pass verdict**, using the stopping rule below.

All truthfulness guardrails in the optimization framework still apply and are not relaxed by this critique. Do not invent experience to satisfy your own critique. If a gap is real, the correct output is to name it, not to write around it. If there is nothing further worth changing, say that directly rather than generating additional recommendations.

## Recommendation count
The optimization framework caps structural-mismatch runs at 2–4 recommendations. That cap is meant to prevent padding a weak match with filler — it is not a reason to leave a documented undersell in place. If this pass finds that six bullets misrepresent real work, fixing six bullets is corrective, not padding. Justify the number of changes you propose either way.

## Stopping rule
Classify this pass as one of the following and state which:

- **Productive pass** — finds *undersells*: bullets that compress, mislabel, or throw away work documented in the source materials. These are pure gain; the experience was always real, it just wasn't legible.
- **Diminishing pass** — finds mostly *reframings*: the same work described with better-targeted vocabulary. Some value, sharply decreasing.
- **Stop** — nothing further is supportable. The only changes left would need a generous reading of the source materials, would drop a hedge from a metric, or would follow the job description's language rather than the user's documented work. Propose none of them.

Then say whether a further review is likely to find more. The optimization pass counts as the first pass and this review as the second; a third is worth it only if this one was still finding undersells.

## Run Mode
This runs in a conversation. Once the inputs are present, do not ask whether to proceed or wait for confirmation: write the full review in one response. Do not output a rewritten resume: the user applies approved changes by hand to a formatted original, so each change has to stay separately visible.

Where a recommendation depends on something the materials do not settle, tag it INFERRED and end the response with a short "Needs confirmation" list of the specific questions the user must answer before using it. If there are none, omit the list. When the user answers, revise only the changes the answers affect and leave the rest standing as written.
