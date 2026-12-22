"""Settings and helpers shared by tailor.py (stage one) and review.py (stage two)."""

import sys
from datetime import datetime
from pathlib import Path

import anthropic

MODEL = "claude-sonnet-5-5"
MAX_TOKENS = 40000
TAILOR_EFFORT = "high"
REVIEW_EFFORT = "medium"

ROOT = Path(__file__).parent
OPTIMIZE_PROMPT = ROOT / "prompts" / "optimize.md"
REVIEW_PROMPT = ROOT / "prompts" / "review.md"
EXAMPLE = "--example" in sys.argv
INPUT_DIR = ROOT / ("examples" if EXAMPLE else "inputs")
RESUME_FILE = INPUT_DIR / "resume.md"
JOB_FILE = INPUT_DIR / "job_description.md"
BACKGROUND_DIR = INPUT_DIR / "background"
OUTPUT_DIR = ROOT / "outputs"


def read(path):
    text = Path(path).read_text(encoding="utf-8")
    if not text.strip():
        sys.exit(f"Stopped: this file is empty: {path}")
    return text


def timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def today():
    return datetime.now().strftime("%Y-%m-%d")


def newest_run():
    runs = sorted(p for p in OUTPUT_DIR.glob("*") if p.is_dir())
    if not runs:
        sys.exit(f"Stopped: no runs found in {OUTPUT_DIR}. Run tailor.py first.")
    return runs[-1]


def build_inputs():
    files = sorted(BACKGROUND_DIR.iterdir())
    visible = [p for p in files if not p.name.startswith(".")]
    wrong_type = [p.name for p in visible if p.suffix != ".md"]
    if wrong_type:
        sys.exit(f"Stopped: non-.md files in {BACKGROUND_DIR}: {wrong_type}")
    if not visible:
        sys.exit(f"Stopped: no .md files in {BACKGROUND_DIR}")

    documents = ""
    for path in visible:
        documents += f'<document name="{path.name}">\n{read(path)}\n</document>\n'

    return (
        f"<resume>\n{read(RESUME_FILE)}\n</resume>\n\n"
        f"<background>\n{documents}</background>\n\n"
        f"<job_description>\n{read(JOB_FILE)}\n</job_description>\n\n"
        f"<today>{today()}</today>"
    )


def show_dry_run(system_prompt, user_message):
    print("===== SYSTEM PROMPT =====")
    print(system_prompt)
    print("===== USER MESSAGE =====")
    print(user_message)
    print("\n--- dry run: nothing was sent ---")
    print(f"system prompt: {len(system_prompt):,} characters")
    words = len(user_message.split())
    print(f"user message: {len(user_message):,} characters, {words:,} words")


def call_model(system_prompt, user_message, effort):
    client = anthropic.Anthropic()
    with client.messages.stream(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system_prompt,
        messages=[{"role": "user", "content": user_message}],
        thinking={"type": "adaptive", "display": "summarized"},
        output_config={"effort": effort},
    ) as stream:
        return stream.get_final_message()


def reply_text(message):
    text = ""
    for block in message.content:
        if block.type == "text":
            text += block.text
    return text


def thinking_text(message):
    text = ""
    for block in message.content:
        if block.type == "thinking":
            text += block.thinking + "\n\n"
    return text


def finished(message):
    return message.stop_reason == "end_turn"


def save(folder, name, text, complete=True):
    if not complete:
        name = name.replace(".md", "_INCOMPLETE.md")
    path = folder / name
    path.write_text(text, encoding="utf-8")
    print("saved to:", path)


def print_run_details(message):
    print("\n--- run details ---")
    print("stop reason:", message.stop_reason)
    print(message.usage)
    if not finished(message):
        print("\n*** WARNING: the model did not finish normally.")
        print("*** This output is incomplete. Do not use it for the next stage.")
