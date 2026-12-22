"""Stage one: run the optimization prompt on the resume, background and job description.

Usage:
    python tailor.py --dry-run    show what would be sent, without calling the API
    python tailor.py              make the call and save the run in outputs/<timestamp>/
    python tailor.py --example    use the fictional candidate in examples/ instead
"""

import sys

from common import (
    EXAMPLE,
    OPTIMIZE_PROMPT,
    OUTPUT_DIR,
    TAILOR_EFFORT,
    build_inputs,
    call_model,
    finished,
    print_run_details,
    read,
    reply_text,
    save,
    show_dry_run,
    thinking_text,
    timestamp,
)


def main():
    system_prompt = read(OPTIMIZE_PROMPT)
    user_message = build_inputs()

    if "--dry-run" in sys.argv:
        show_dry_run(system_prompt, user_message)
        return

    message = call_model(system_prompt, user_message, TAILOR_EFFORT)
    text = reply_text(message)

    name = timestamp() + ("_example" if EXAMPLE else "")
    run_folder = OUTPUT_DIR / name
    run_folder.mkdir(parents=True)
    save(run_folder, "prompt.md", system_prompt)
    save(run_folder, "input.md", user_message)
    save(run_folder, "stage1.md", text, complete=finished(message))
    save(run_folder, "stage1_thinking.md", thinking_text(message))

    print(text)
    print_run_details(message)


if __name__ == "__main__":
    main()
