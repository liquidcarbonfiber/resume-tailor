# Prompt Review Checklist

## Purpose

Use this to review a prompt that Claude has written or revised, usually a markdown file, before it is put to use. The aim is to catch the few problems that cause poor output, stalled work, or invented facts, and then stop.

This is one review, not a polishing loop. Past the first round of fixes, more editing tends to make a prompt longer and more rigid without making its output better.

## How to run it

1. Read the prompt once, start to finish, as the model that will receive it. You have only the page and the inputs it says you will be given. You have nothing from the conversation that produced it.
3. Apply a "when it applies" check only if its condition is true for this prompt.
4. Write the report in the format below, then stop.

## Every time

1. **Stands alone.** A capable reader who never saw the originating conversation could do the task from this page. Every name, file, number, and term the prompt relies on is either defined in it or arrives as a stated input. This is the most common failure, because the writer knows things the reader does not.
2. **One deliverable, and done is defined.** You can say in one sentence what the reader must produce and how it knows it has finished. An unclear finish line is the main cause of stalling and over-analysis.
3. **No conflicts.** Any two instructions can both be obeyed. Check counts, limits, and "only" statements against the sections the prompt also requires.
4. **Gaps have an instruction.** The prompt says what to do when information is missing, unclear, or not in the supplied material: say so, mark it as an assumption, or ask. Without this, the reader fills the gap with something plausible.
5. **Constraints carry their reason.** A rule with a reason lets the reader handle a case the rule did not anticipate. A bare rule gets applied too literally or too broadly.
6. **No shouting.** No capitals, absolutes, or repetition used for emphasis. These make the reader apply the rule everywhere, including where it does not belong.
7. **Detail sits on the hard part.** The words go to the judgment calls a smart newcomer would get wrong. Generic lines such as "be thorough" or "be accurate" can be removed.

## When it applies

| If the prompt… | Then check that… |
|---|---|
| produces output that code will parse | the exact format and fields are specified |
| is a template with material inserted into it | the inserted material is clearly marked off, and there is an instruction for an empty or cut-off insert |
| asks for facts drawn from supplied material | it says to use only that material, to say when something is not there, and to point to where each fact came from |
| includes examples | there are several, they differ from each other, and they are labelled as illustrations (a single example gets copied closely) |
| has a real limit on length or count | the number is stated along with why it exists |
| asks for a recommendation | it names the criterion that decides |
| runs unattended, with no follow-up turn | every point where an earlier version could ask the user now has a default |
| receives another prompt, or another run's output, as input | it says which parts of that input are rules to follow and which are reference, and how to treat items in it that are still unconfirmed |
| produces high-stakes output | checking is done by a separate pass, not by a self-check instruction inside the same prompt |

## When the prompt is a revision of an earlier one

- Review the changed parts and the places they touch. Leave unchanged, already-tested text alone, even where you would phrase it differently. Text that has produced good output is evidence; a rewording is a guess.
- For each thing the earlier version got from conversation (a question it could ask, a fact the user supplied in a later turn), confirm the new version gets it from somewhere.
- Look for wording left over from the earlier mode that no longer matches how the prompt runs.
- If the earlier version is available, compare the two. If it is not, say in the report that the comparison was not done.

## Do not add these

- **A one-line role or persona.** The context does that work; the line adds little.
- **"Decide first, then justify."** Committing before reasoning produces rationalization. If the reader of the output wants the verdict at the top, ask for that as presentation order.
- **Caps on reasoning steps, or "do not revise."** These treat a symptom. A clear definition of done handles the cause.
- **Key rules repeated at the end.** Repetition causes over-application.
- **A numeric score for the prompt.** A score invites editing to raise the score.
- **Shortening for its own sake.** Prompts fail more often from too little detail on the hard part than from length.

## Report format

- **Verdict:** ready, or ready after the fixes below.
- **Fails:** for each, the check it failed, the quoted line, and the fix.
- **Left alone on purpose:** up to three things that look imperfect but are not worth changing, with a short reason.
- **Not checked:** anything the review could not cover, such as a comparison against an earlier version that was not available.

## Stop rule

One review. Fix only what failed. After fixing, confirm each edit does not conflict with the text around it, and do not review again.

From then on, a change needs evidence from a real run: a specific problem in the output, traced to a specific line in the prompt. If a run's output is fine, the prompt is finished, even when an improvement is easy to imagine.

The first real run is the actual test. Read its output against the prompt's own definition of done.
