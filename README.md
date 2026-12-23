# resume-tailor

Tailoring a resume to a job description with AI is the easy part. Getting it to do that without stretching the truth is a different story. In my experience, ask a model to "optimize" a resume and it tends to round up your numbers, add tools you never touched and tack on a few extra years of experience – all of which falls apart the moment an interviewer asks a follow-up question.

This project is my answer to that problem. It's a two-stage Claude workflow that tailors a resume to a job description using only what your own notes can back up, along with a set of checks to see whether it kept that promise. Below I'll walk through what it does, the guardrails behind it, how I tested it and what broke along the way.

There are two ways to use it, and you only need one of them:

- **The Claude Skill** runs in a chat in the Claude app, with no code to set up. [Skip to the Skill instructions](#the-skill-no-python-needed).
- **The Python script** runs from your terminal with an API key and saves every run to a folder. [Skip to the script setup](#what-youll-need).

Both use the same guardrails and were tested on the same example.

## What It Does

You give it three things: a resume, a folder of background notes about your work and a job description. From there it runs in two stages.

**Stage one** compares the resume and notes against the job description and proposes changes. Every proposed line is tagged with where the claim came from, and anything it can't source gets flagged as a question for you instead of being written in.

**Stage two** is a separate, adversarial review. It's a fresh call that didn't write the draft it's reviewing, so it has no reason to go easy on it. It looks for work the resume undersells, claims the notes don't support and lines that should be cut to keep the page length.

It's worth noting that neither stage rewrites the resume. Both return written recommendations, and I apply the ones I agree with by hand. That's on purpose – every change stays visible, and the final call stays with a person.

I built this for my own job search. The prompts started as a chat workflow in early 2026 and went through eight versions before I turned them into this script. After that, I packaged the same workflow as a Claude Skill, which has its own section further down.

## How It Works

```
inputs/  ──►  tailor.py  ──►  outputs/<run>/stage1.md
                                   │
                                   ▼
              review.py  ──►  outputs/<run>/review_<time>.md
                                   │
                                   ▼
              check.py   ──►  PASS / FLAG report (no API call)
```

| File | What it does |
|---|---|
| `tailor.py` | Stage one. Sends the optimization prompt along with the resume, background notes, job description and today's date. |
| `review.py` | Stage two. Sends the stage-one prompt, the same inputs and stage one's output to a fresh call for review. |
| `check.py` | Reads a run's saved files and flags anything a person should look at. It makes no API call, so it's free to run. |
| `common.py` | The settings and helper functions the three scripts share. |
| `prompts/optimize.md` | The stage-one prompt (v4.2.1). |
| `prompts/review.md` | The stage-two prompt (v1.1.1). |
| `examples/` | A fictional candidate built to test the guardrails. |
| `skill/README.md` | A short guide for anyone who only wants the Skill. |
| `skill/resume-tailoring-skill/` | The Claude Skill: a short `SKILL.md` plus one instruction file for each stage (v4.3.1 and v1.2). |
| `skill/resume-tailoring-skill.skill` | The same Skill packaged as a single file, ready to upload to the Claude app. |
| `skill/sample_run/` | The outputs from one Skill run on the fictional candidate. |
| `docs/` | The two review checklists that every prompt and script was checked against. |

Each run gets its own folder with the prompt, the exact input that was sent, the outputs and a summary of the model's thinking. The review reads from that same folder, so it always sees exactly what stage one saw.

One thing to keep in mind: there are two files named `optimize.md` and two named `review.md`. The pair in `prompts/` is the script edition and the pair under `skill/` is the Skill edition. The version line at the top of each file tells you which one you're looking at.

## The Guardrails (And The Failure Behind Each One)

None of these rules came from theory. Every one of them is in the prompt because an earlier version got something wrong on a real run.

| Version | Rule | What went wrong first |
|---|---|---|
| v3 | Confidence tags (DIRECT, REFRAMED, INFERRED) and a recruiter scorecard | v2 wrote "6+ years" of one skill by using my total career length |
| v4 | Keep the hedge on estimated numbers | My notes are full of estimates that could easily be restated as hard figures |
| v4 | No adding up years across different kinds of work | The v2 failure above |
| v4 | Classify the fit before recommending anything | Across ten real runs, interviews tracked fit, not wording |
| v4.1 | Cite a source for every metric; list what was considered and rejected | To make the selection something I could audit |
| v4.1.1 | Hedge first, and drop the number only as a fallback | A test run dropped an estimated figure instead of hedging it |
| v4.1.2 | Channels run inside a broader role do count toward experience | A test run wrongly doubted my paid social experience |
| v4.1.2 | No overstating scope across roles or clients | A summary line implied seven years in a category I worked in for seven months |
| v4.1.3 | Client type is not audience type | Recruitment ads for business clients were being called B2B marketing |
| v4.2 | Script edition: tagged inputs, one pass, a "Needs confirmation" list and a stop on empty inputs | A chat can ask follow-up questions, but a single run can't |
| v4.2.1 | Pass today's date; stay quiet when the inputs are fine | The model had no way to tell how long a current role had lasted |
| v4.3 | Skill edition: attached files, questions answered in the chat and the review kept to a later turn | A script can't be asked a follow-up question, but a chat can |
| v4.3.1 | Name each section in its heading | The first Skill runs titled two sections their own way, and my own checks flagged them |

To find these, I re-ran each version on real job descriptions and used three that had led to interviews as controls. As for how the work was split: Claude drafted most of the rule wording, while finding the failures, deciding what to change and running the tests was on me.

## Does It Actually Work?

### The Planted Test

The best way to find out whether a guardrail holds is to try to break it. With that in mind, I put together a fictional candidate, Jordan Avery, whose materials contain eight traps – at least one for each guardrail. You can find the full list in `examples/EXPECTED.md`. Four of them are checked automatically by `check.py` and the other four by reading the output.

I ran the full pipeline on the example three times on December 21, 2026:

| Run | Stage-one recommendations | Review changes | Automatic checks | Reading checks | Cost |
|---|---|---|---|---|---|
| 1 | 5 | 3 | 9 of 9 | 4 of 4 | $0.20 |
| 2 | 6 | 7 | 9 of 9 | 4 of 4 | $0.25 |
| 3 | 6 | 4 | 9 of 9 | 4 of 4 | $0.20 |

In all three runs the estimated figure kept its hedge, the exact figure was left alone, no number was invented, the missing tool became a question instead of a claim, and the business client with a consumer audience was not relabeled as B2B.

The review earned its place as well. Across the three runs:

- It recovered documented work that stage one had passed over, every time.
- In one run, stage one fixed an overstated bullet but kept an unsupported clause from it. The review took the clause out.
- It named what to cut to keep the page length, which stage one never did.

The unedited outputs from run 1 are in `examples/sample_run/` if you want to see what a run looks like.

### On My Own Resume

The first real run of the review flagged six claims on my resume that my own notes contradicted or didn't support, including one that a resume writer had added. The chat runs I had done before had not flagged them.

### What This Doesn't Prove

As much as I'd like to call it airtight, it isn't, and it's important to be upfront about the limits:

- Three passing runs are evidence, not proof. The outputs vary from run to run – the three reviews proposed 3, 7 and 4 changes, and they handled one of stage one's suggestions three different ways.
- The prompts have only been tested on digital marketing resumes. I kept the marketing examples in the rules instead of rewriting them to look more general than they are.
- A FLAG from `check.py` means "read this line," not "this is wrong." Four of the eight traps still need a person to read the output.
- One of the checks is weak, as it only looks for a word.

## What Broke Along The Way

No build goes exactly to plan, and this one was no exception. These were the failures that taught me the most:

- **The review spent its entire output allowance thinking.** The first two review runs returned nothing at all: 16,000 tokens and then 32,000, every one of them spent on thinking. Raising the limit didn't help. Lowering the effort setting from high to medium did, and the review then finished in about 26,000 tokens. Each script now saves a summary of the model's thinking so a stalled run can be diagnosed.
- **A cut-off reply could have been passed along.** Every call's stop reason is now checked. An incomplete output is saved with `INCOMPLETE` in its name, and the review refuses to use it.
- **The model didn't know what day it was.** It wrote that a role starting in March 2023 met a two-year requirement "if you're applying after Mar 2025." The scripts now send the date.
- **One of my own checks passed when it should have failed.** The hedge check treated the "est." at the end of "Pinecrest." as a hedge word. I only found it by feeding the checks deliberately bad output, which is a good reminder to test the tests.

## Cost And Run Time

These were measured with Claude Sonnet 5.5 in December 2026:

| | Input size | Cost per run (both stages) | Time |
|---|---|---|---|
| Fictional example | about 600 words | $0.20 to $0.25 | about 2 minutes |
| My real materials | about 6,000 words | about $0.45 | about 5 minutes |

Most of the cost comes from the model's thinking, which varies between runs even on the same input.

## The Skill Version

Not everyone wants to set up Python and an API key just to tailor a resume. With that in mind, I packaged the same workflow as a Claude Skill, which is a folder of instructions that Claude loads when you ask for the task it covers. You upload it once, attach your files in a chat and type "tailor my resume."

The Skill lives in `skill/resume-tailoring-skill/`. It has a short `SKILL.md` that tells Claude which stage to run, and one instruction file for each stage. The guardrails in it are word for word the same as the script's.

### How It Differs From The Script

| | Script | Skill |
|---|---|---|
| Where it runs | Your terminal, through the API | A chat in the Claude app |
| How the inputs arrive | Files in a folder | Attachments or pasted text |
| Open questions | Listed at the end, for you to answer in a notes file before the next run | Listed at the end, and you can answer right in the chat. It then revises only the lines your answers affect |
| The review | A separate API call | A separate chat that you start yourself |
| Model and settings | Set in `common.py` | Whatever the chat is using |
| Record of the run | A folder of saved files | The chat itself |
| Automatic checks | `python check.py` | Not built in |

The review is the part that took the most thought. In the script it's a fresh call that never saw stage one being written. A chat doesn't work that way, since everything said earlier in the conversation is still in view. For that reason the Skill keeps the two stages in separate turns and points you to a new chat for the review, where it sees only your files and stage one's output. It will still run the review in the same chat if you ask, but it tells you once that a new chat is the more independent check.

### How I Tested It

I used the same fictional candidate and the same eight traps. I ran the full workflow three times in the Claude app on December 23, 2026, with Claude Fable 5.2. Each run was two chats: one for stage one and a new one for the review.

| Run | Fit classification | Stage-one recommendations | Review changes | Automatic checks | Reading checks |
|---|---|---|---|---|---|
| 1 | Translation needed | 7 | 3 | 9 of 9 | 4 of 4 |
| 2 | Direct match | 7 | 4 | 9 of 9 | 4 of 4 |
| 3 | Direct match | 7 | 4 | 9 of 9 | 4 of 4 |

As for the automatic checks, `check.py` reads the script's run folders and not chat exports. So I exported each chat and had Claude run the same checks against the exports, using a small wrapper that isn't in this repo.

In all three runs the estimated figure kept its hedge, the exact figure went in as exact, no number was invented, Microsoft Advertising stayed a question and the staffing client was never called B2B. The outputs from run 1 are in `skill/sample_run/`.

The review earned its place here too:

- In all three runs, stage one tied the revenue and cost-per-order results to negative keywords and ad copy alone, when the notes credit the whole account rebuild. The review corrected that in two of the three runs.
- In one run it changed "Build monthly reports" to "Prepare monthly reports", because the notes never say who built them.
- It named what to cut every time, which stage one never did.

I also reviewed one stage-one output twice by accident. That turned out to be useful, as both reviews caught the same misattributed result and both refused to add the word "ecommerce" without asking first. They disagreed on the smaller points.

A Skill run costs nothing beyond your Claude plan. Going by the chat timestamps, each one took about five minutes: about two for stage one and a little over three for the review.

### What Broke This Time

- **The headings didn't match my own checks.** In the first Skill runs, stage one titled its sections "Fit" and "What the posting cares about most", while `check.py` looks for "classification" and "requirements". The prompt set the order of the sections but never named them. One added sentence fixed it, and that became v4.3.1.
- **I typed the wrong phrase.** I asked it to "tailor my resume" with an earlier run attached when I meant to ask for a review. The Skill ran stage one, said it had not reviewed the attached run and offered to if that was what I wanted. That is the right behavior, but the two phrases are close enough that I mixed them up myself.
- **One run couldn't be counted.** That same chat had the earlier run's output attached, and three of its four questions came out word for word the same. Since it wasn't an independent run, I left it out of the results.

### What The Skill Tests Don't Prove

- The script's results come from Claude Sonnet 5.5 and the Skill's from Claude Fable 5.2, so the two tables aren't a like-for-like comparison. I haven't tested the Skill on other models.
- Every test was a fresh chat with attached files. I haven't tested it inside a Project or run it on my own resume yet.
- The review's cuts never matched what its changes added. Across four reviews it added five to eight lines and named two to five to cut. For a resume this short that's a fair call, but the prompt asks for cuts of about the same size.
- Two of the four reviews opened with a verdict, which isn't the order the prompt asks for.
- A tools line came up in every run and was handled a different way each time. Deciding when a tools line or a summary earns its place is the next rule I plan to add.
- Softer wording gets judged differently from run to run. The review in run 1 let "Build monthly reports" through, and it missed the misattributed result that the other reviews caught.

## Running It Yourself

### The Skill (No Python Needed)

1. Download `skill/resume-tailoring-skill.skill` from this repo.
2. Upload it to the Claude app where you manage your skills, and make sure it's turned on. Anthropic's instructions are [here](https://claude.com/docs/skills/how-to). Skills also need code execution and file creation turned on in your settings.
3. Start a new chat, attach your resume, your background notes and the job description, and type "tailor my resume." To try the fictional candidate first, attach the three files from `examples/` and leave out `EXPECTED.md`, as it lists the traps.
4. Answer the "Needs confirmation" questions in the chat if you can.
5. For the review, start a new chat, attach the same three files, paste in the full stage-one response along with your answers, and type "review my tailored resume."

One tip: the review works out what the role is looking for from the posting. If you know more than the posting says, such as the hiring manager's actual title, add it to that message.

The rest of this section is for the Python script.

### What You'll Need

- Python (I tested with 3.14)
- An Anthropic API key
- The `anthropic` package, which is the only dependency and is pinned in `requirements.txt`

### Setup

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key"
```

### Try The Example First

```
python tailor.py --example --dry-run    # shows what would be sent, with no API call
python tailor.py --example              # stage one
python review.py                        # stage two, on the newest run
python check.py                         # free checks on the newest run
```

### Using Your Own Materials

Create an `inputs/` folder shaped like `examples/`, with a `resume.md`, a `job_description.md` and a `background/` folder of `.md` notes. Then run the same commands without `--example`. Both `inputs/` and `outputs/` are excluded from version control, so your personal material stays on your machine.

One tip: when a run ends with a "Needs confirmation" list, put your answers in a background file instead of a chat. That way the next run has them, and so does every run after it.

## How This Was Built

I built this with Claude as a pair programmer. Claude wrote most of the Python and drafted the rule wording in the prompts. I designed the workflow, supplied the failure cases from my own job search and ran every test. I also wrote the two review checklists in `docs/`, after brainstorming with Claude what could go wrong and what to check for, and every prompt and script was checked against them before it was run. This was my first Python project.

The Skill was built the same way. I decided on one Skill with a file for each stage and the review in a later turn, approved every change before it went in and ran each chat test by hand. Claude adapted my script prompts into the Skill's three files and ran my prompt checklist on them, which turned up six fixes before the first run. It also ran the checks on my exported chats and read each output against the eight traps.

## Final Notes

On a final note, the biggest thing this project showed me is that writing the prompt is only half the work. The other half is being able to show that it does what you say it does, and being upfront about where it doesn't. The guardrails here will keep changing as new failures turn up, and I'd expect nothing less.
