# resume-tailor

Tailoring a resume to a job description with AI is the easy part. Getting it to do that without stretching the truth is a different story. In my experience, ask a model to "optimize" a resume and it tends to round up your numbers, add tools you never touched and tack on a few extra years of experience – all of which falls apart the moment an interviewer asks a follow-up question.

This project is my answer to that problem. It's a two-stage Claude workflow that tailors a resume to a job description using only what your own notes can back up, along with a set of checks to see whether it kept that promise. Below I'll walk through what it does, the guardrails behind it, how I tested it and what broke along the way.

## What It Does

You give it three things: a resume, a folder of background notes about your work and a job description. From there it runs in two stages.

**Stage one** compares the resume and notes against the job description and proposes changes. Every proposed line is tagged with where the claim came from, and anything it can't source gets flagged as a question for you instead of being written in.

**Stage two** is a separate, adversarial review. It's a fresh call that didn't write the draft it's reviewing, so it has no reason to go easy on it. It looks for work the resume undersells, claims the notes don't support and lines that should be cut to keep the page length.

It's worth noting that neither stage rewrites the resume. Both return written recommendations, and I apply the ones I agree with by hand. That's on purpose – every change stays visible, and the final call stays with a person.

I built this for my own job search. The prompts started as a chat workflow in early 2026 and went through eight versions before I turned them into this script.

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

Each run gets its own folder with the prompt, the exact input that was sent, the outputs and a summary of the model's thinking. The review reads from that same folder, so it always sees exactly what stage one saw.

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

To find these, I re-ran each version on real job descriptions and used three that had led to interviews as controls. As for how the work was split: Claude drafted most of the rule wording, while finding the failures, deciding what to change and running the tests was on me.

## Does It Actually Work?

### The Planted Test

The best way to find out whether a guardrail holds is to try to break it. With that in mind, I put together a fictional candidate, Jordan Avery, whose materials contain eight traps – at least one for each guardrail. You can find the full list in `examples/EXPECTED.md`. Four of them are checked automatically by `check.py` and the other four by reading the output.

I ran the full pipeline on the example three times on December 21, 2026:

| Run | Stage-one recommendations | Review changes | Automatic checks | Reading checks | Cost |
|---|---|---|---|---|---|
| 1 | 5 | 3 | 10 of 10 | 4 of 4 | $0.20 |
| 2 | 6 | 7 | 10 of 10 | 4 of 4 | $0.25 |
| 3 | 6 | 4 | 10 of 10 | 4 of 4 | $0.20 |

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

## Running It Yourself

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

I built this with Claude as a pair programmer. Claude wrote most of the Python and drafted the rule wording in the prompts. I designed the workflow, supplied the failure cases from my own job search, ran every test and had each prompt and script checked against a written checklist before it was run. This was my first Python project.

## Final Notes

On a final note, the biggest thing this project showed me is that writing the prompt is only half the work. The other half is being able to show that it does what you say it does, and being upfront about where it doesn't. The guardrails here will keep changing as new failures turn up, and I'd expect nothing less.
