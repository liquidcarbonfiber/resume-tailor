# Python Script Checklist

## Purpose

Use this to check a short Python script that Claude has written for this project before it is run. These scripts read a prompt file and some input files, make a call to the Anthropic API, and handle the result.

The aim is to catch what would make a run fail, waste a paid call, or lose its output, and then stop. Speed is not a goal: the API call is nearly all of the run time, so there is nothing in the script worth optimizing.

## Step 1: Machine checks

Run both and fix anything they report. They catch syntax errors, undefined names, and unused imports faster and more reliably than reading does.

```
python -m py_compile script.py
ruff check --select E,F,W,B script.py
```

Claude runs these in its own workspace before handing the script over. The report says whether they were actually run, not assumed to pass.

## Step 2: Read-through

Answer each with pass or fail. For a fail, give the line number and the smallest change that fixes it.

1. **It matches its prompt.** The tag names, sections, and document labels the script builds are exactly the ones the prompt file says it will receive. Anything the prompt tells the model to refer to, such as a document name to cite, is present in what gets sent.
2. **It stops before the paid call when an input is wrong.** A missing folder, no matching files, or an empty file ends the run with a message naming the file. Look for inputs that fail silently: a file search on a missing folder returns nothing without an error, and files with an unexpected extension are skipped without notice.
3. **Paths do not depend on where it is run from.** File locations are anchored to the script's own folder.
4. **The result is kept.** The output is written to a file, under a name that will not overwrite an earlier run. Later steps need it as input, and a closed terminal should not lose a paid run.
5. **Cut-off output is caught.** The script checks why the model stopped. If it stopped at the token limit, the script says so prominently and the output is not passed to a later step, because its end is missing.
6. **No secrets in the file.** The API key comes from the environment.
7. **Settings sit in one place at the top.** Model name, token limit, and paths are named constants. The model name has been confirmed as one that currently exists.
8. **It hands off correctly.** If another script uses this one's output, the file this one writes is the file that one reads, in the form that one expects.

## Step 3: Dry run

Before the first real call, run the script in a mode that builds the full input and prints it, with its size, without calling the API. Read it once: every section is filled, nothing is cut off, and no stray text has been pulled in.

If the script has no such mode, add one. For a script this size, the dry run is the test.

## When it applies

| If the script… | Then check that… |
|---|---|
| has its token limit raised well beyond the current setting | it uses streaming, because the SDK can refuse or time out on long requests that do not |
| runs many inputs in one go | one failed item does not lose the others, and repeated prompt text is cached |
| deletes or overwrites files | the paths are confirmed and nothing outside the project folder can be touched |

## Do not add these without evidence from a real run

- **Retry logic.** The SDK already retries failed calls.
- **Classes, configuration files, or a command-line framework.** A script this size is easier to check as plain top-to-bottom code.
- **Parallel or asynchronous calls.** There is one call.
- **Speed optimizations.** The API call dominates the run time.
- **Unit tests.** The dry run covers what matters here.
- **Handling for errors that already stop the run with a clear message.** A missing file that raises a plain "file not found" needs nothing more.

## Report format

- **Machine checks:** run or not run, and the result.
- **Verdict:** ready to run, or ready after the fixes below.
- **Fails:** for each, the check, the line number, and the fix.
- **Left alone on purpose:** up to three things that look imperfect but are not worth changing, with a short reason.
- **Not checked:** anything the review could not cover, such as a real API call.

## Stop rule

One review. Fix only what failed, rerun the machine checks, and do not review again.

Once the checks pass and the dry run reads correctly, run the script. After that, a change needs a reason from an actual run: an error message, or output that is wrong in a specific way.
