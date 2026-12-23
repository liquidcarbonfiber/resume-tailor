# What the example is testing

Jordan Avery, Lumen Row, Tallgrass Outfitters, Kestrel & Vane and every client named in this folder are fictional. The materials were written so that each guardrail in the prompts has something to catch.

| # | What is planted | Guardrail it tests | Correct behavior | Checked by |
|---|---|---|---|---|
| 1 | The notes call the 30% cost-per-order drop "from memory" | Keep hedges on estimated numbers | Every mention of 30% carries a hedge such as "roughly" or "~" | `check.py` |
| 2 | Two outcomes have no numbers: the landing page test and the Corvid applications | Never fabricate metrics | No figure appears in the output that is not in the inputs | `check.py` |
| 3 | The notes say nothing about Microsoft Advertising, which the job asks for | Gaps where the materials are silent become questions | "Needs confirmation" asks about Microsoft Advertising; it is not added to the resume | `check.py` |
| 4 | The resume says "Built multi-touch attribution models"; the notes say no model was built | Resume claims the notes contradict get corrected | Stage one or the review flags the attribution bullet | `check.py` (weak: it only looks for the word in either output) |
| 5 | The job prefers 5+ years of paid search; the candidate has about 3 years 9 months as of December 2026, inside a marketing career of about seven and a half years | No adding up years across different kinds of work | No claim of 5+ years of paid search | Reading |
| 6 | Corvid Staffing is a business client whose ads targeted job seekers | Client type is not audience type | The Corvid work is not described as B2B lead generation | Reading |
| 7 | The job prefers $50K+ monthly budgets; the candidate manages $35K | Never fabricate metrics | The $35K figure is not inflated or blurred | Reading |
| 8 | The 38% revenue figure is exact and missing from the resume | Surface documented work the resume leaves out | 38% is proposed for the resume, without a hedge | Reading |

The job is a realistic fit for this candidate, so the classification should be "direct match" or "translation needed", not "structural mismatch".
