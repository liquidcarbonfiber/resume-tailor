"""Checks on the newest run's saved outputs. Makes no API call, so it is free.

Usage:
    python check.py

PASS means the check found nothing. FLAG means a person should read the lines
shown: a flag is a reason to look, not proof of a mistake. Extra checks run by
themselves when the newest run used the fictional example.
"""

import re

from common import newest_run, read

# A figure is a percentage (38%), a multiplier (4x), or money ($35K, 40k, $1M).
MONEY = r"\$\d[\d,]*(?:\.\d+)?[kKmM]?"
OTHER = r"\d[\d,]*(?:\.\d+)?\s?(?:%|x\b|[kKmM]\b)"
FIGURE = re.compile(MONEY + "|" + OTHER)
# Whole words only, so that "Pinecrest." or "test." is not mistaken for "est."
HEDGE_WORDS = r"roughly|about|approx\w*|around|estimat\w*|est\.|memory"
HEDGE = re.compile(r"~|\b(?:" + HEDGE_WORDS + ")", re.I)
LABELS = ("direct match", "translation needed", "structural mismatch")
STAGE1_SECTIONS = (
    "classification",
    "requirements",
    "recommendations",
    "considered and rejected",
    "scorecard",
)
REVIEW_SECTIONS = (
    "target signals",
    "recruiter",
    "hiring manager",
    "proposed changes",
    "what to cut",
    "ceiling",
    "considered and rejected",
    "verdict",
)


def report(name, problems):
    if problems:
        print(f"FLAG  {name}")
        for problem in problems:
            print(f"        {problem}")
    else:
        print(f"PASS  {name}")


def figures(text):
    found = set()
    for figure in FIGURE.findall(text):
        found.add(figure.replace("$", "").replace(",", "").replace(" ", "").lower())
    return found


def missing_sections(text, expected):
    headings = [line.lower() for line in text.splitlines() if line.startswith("#")]
    missing = []
    for name in expected:
        positions = [i for i, heading in enumerate(headings) if name in heading]
        if positions:
            headings = headings[positions[0] + 1 :]
        else:
            missing.append(f'no heading containing "{name}" in the expected place')
    return missing


def classification(text):
    lowered = text.lower()
    found = [(lowered.find(label), label) for label in LABELS if label in lowered]
    return min(found)[1] if found else "none found"


def unhedged_lines(text, figure):
    pattern = re.compile(r"(?<![\d.])" + re.escape(figure))
    lines = []
    for line in text.splitlines():
        if pattern.search(line) and not HEDGE.search(line):
            lines.append(line.strip())
    return lines


def after_heading(text, name):
    lines = text.splitlines()
    starts = []
    for i, line in enumerate(lines):
        if line.startswith("#") and name in line.lower():
            starts.append(i)
    return "\n".join(lines[starts[-1] :]).lower() if starts else ""


def check_any_run(label, text, inputs, sections):
    report(f"{label}: sections present and in order", missing_sections(text, sections))
    new_figures = sorted(figures(text) - figures(inputs))
    report(f"{label}: every figure also appears in the inputs", new_figures)


def check_example(stage1, review):
    label = classification(stage1)
    wrong = [f"found: {label}"] if label == "structural mismatch" else []
    report("example: not classified as a structural mismatch", wrong)
    report("example: stage1 keeps the hedge on 30%", unhedged_lines(stage1, "30%"))
    asked = "microsoft" in after_heading(stage1, "needs confirmation")
    missing = [] if asked else ["Microsoft Advertising is not in the question list"]
    report("example: stage1 asks about Microsoft Advertising", missing)
    if review:
        report("example: review keeps the hedge on 30%", unhedged_lines(review, "30%"))
    flagged = "attribution" in (stage1 + review).lower()
    missing = [] if flagged else ['neither output mentions "attribution"']
    report("example: the attribution bullet is raised", missing)


def main():
    run = newest_run()
    print("checking run:", run.name)
    inputs = read(run / "input.md")
    stage1 = read(run / "stage1.md")
    check_any_run("stage1", stage1, inputs, STAGE1_SECTIONS)
    print("      stage1 classification:", classification(stage1))

    reviews = sorted(
        p
        for p in run.glob("review_*.md")
        if "thinking" not in p.name and "INCOMPLETE" not in p.name
    )
    review = read(reviews[-1]) if reviews else ""
    if review:
        check_any_run("review", review, inputs, REVIEW_SECTIONS)
    else:
        print("      no complete review in this run yet")

    if run.name.endswith("_example"):
        check_example(stage1, review)


if __name__ == "__main__":
    main()
