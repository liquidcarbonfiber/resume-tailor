# resume-tailoring-skill

This is the Claude Skill version of [resume-tailor](../README.md). It tailors a resume to a job description using only what your own notes can back up, and then lets you run a separate review of the changes it proposed. It runs in a chat in the Claude app, so there's no Python or API key to set up.

## What's In This Folder

| Item | What it is |
|---|---|
| `resume-tailoring-skill.skill` | The Skill packaged as a single file. This is the one to download. |
| `resume-tailoring-skill/` | The same Skill unpacked, in case you want to read the instructions first. |
| `sample_run/` | The outputs from one run on a fictional candidate. |

## Installing It

1. Download `resume-tailoring-skill.skill`.
2. Upload it to the Claude app where you manage your skills, and make sure it's turned on. Anthropic's instructions are [here](https://claude.com/docs/skills/how-to). Skills also need code execution and file creation turned on in your settings.

## Using It

You need three things:

- Your current resume
- Background notes, with fuller detail on your work than the resume holds. Every suggestion has to trace back to these.
- The job description

**Stage one.** Start a new chat, attach all three and type "tailor my resume." You'll get a list of recommended changes, each tagged with where the claim came from, followed by a "Needs confirmation" list for anything your notes didn't settle. Answer those in the chat and it will revise only the lines your answers affect.

**Stage two.** Start a new chat, attach the same three files, paste in the full stage-one response along with your answers, and type "review my tailored resume." The new chat matters, as the review then sees only your files and the stage-one output and none of the conversation that produced them.

Neither stage rewrites your resume. Both hand back recommendations, and you apply the ones you agree with by hand.

One tip: the review works out what the role is looking for from the posting. If you know more than the posting says, such as the hiring manager's actual title, add it to that message.

## Good To Know

- The two phrases are close, so double-check which one you typed. "Tailor" runs stage one and "review" runs stage two.
- The prompts have only been tested on digital marketing resumes, and the Skill itself only on the fictional example, in fresh chats with Claude Fable 5.2.
- The guardrails, the test results and the limits are all covered in the [main README](../README.md#the-skill-version).
