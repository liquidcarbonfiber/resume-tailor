"""Stage two: run the adversarial review on the newest stage-one run.

It reads the prompt, input and output that tailor.py saved for that run, so the
review always sees exactly what stage one saw.

Usage:
    python review.py --dry-run    show what would be sent, without calling the API
    python review.py              make the call and save the review with that run
"""

import sys

from common import (
    REVIEW_EFFORT,
    REVIEW_PROMPT,
    call_model,
    finished,
    newest_run,
    print_run_details,
    read,
    reply_text,
    save,
    show_dry_run,
    thinking_text,
    timestamp,
)


def main():
    run_folder = newest_run()
    stage1_file = run_folder / "stage1.md"
    if not stage1_file.exists():
        sys.exit(f"Stopped: no complete stage1.md in {run_folder}. Rerun tailor.py.")
    print("reviewing run:", run_folder.name)

    system_prompt = read(REVIEW_PROMPT)
    user_message = (
        "<optimization_framework>\n"
        f"{read(run_folder / 'prompt.md')}\n"
        "</optimization_framework>\n\n"
        f"{read(run_folder / 'input.md')}\n\n"
        f"<proposed_changes>\n{read(stage1_file)}\n</proposed_changes>"
    )

    if "--dry-run" in sys.argv:
        show_dry_run(system_prompt, user_message)
        return

    message = call_model(system_prompt, user_message, REVIEW_EFFORT)
    text = reply_text(message)
    stamp = timestamp()
    save(run_folder, f"review_{stamp}.md", text, complete=finished(message))
    save(run_folder, f"review_{stamp}_thinking.md", thinking_text(message))

    print(text)
    print_run_details(message)


if __name__ == "__main__":
    main()
