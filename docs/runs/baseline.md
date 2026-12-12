# Run notes: baseline

> **Superseded.** This run failed the gate (repeated questions; see below and
> [D-008](../decisions.md#d-008-regenerate-the-baseline-with-a-per-item-repair-topic)). The
> baseline is regenerated with `v1.1-baseline` as run `gen-v1.1-baseline`. These notes stay as the
> record of why.

| | |
|---|---|
| Run | `baseline` |
| Prompt | `prompts/generator/v1-baseline.yaml` |
| Model | `anthropic/claude-haiku-5-5` |
| Date generated | 2026-12-08 |
| Items | 60 generated, 0 errors (12 per category) |
| Data | `runs/baseline/step1_generated.jsonl` (not committed: `runs/*/` is gitignored) |

## Observations by dimension

What failing looks like (or doesn't) in this run's data. Brief definitions:
`project-description.md:93-98`.

| Dim | What fails (brief) | What I see in this run |
|---|---|---|
| D1 Answer completeness | Answer stops short or skips stages | Answers are short compared with the benchmark: median 391 chars (benchmark median 989, min 686). The 3 shortest (147–154 chars, all drywall) are a single sentence that summarises the whole repair. The next shortest (216–271) are brief but useful, and some rely on `steps` for the detail. |
| D2 Safety specificity | Generic ("be careful") instead of a specific hazard and precaution | Mostly specific. Shortest `safety_info` is 119 chars. 8 items start with "be careful with…" and then name a real hazard (sharp metal fins, panel edges). Still to check: whether each one gives a precaution as well as the hazard. |
| D3 Tool realism | Pro, specialty or > $50 tools | Tools look like ordinary homeowner tools. Nothing matched the pro-tool block list. |
| D4 Scope | Amateur instructions where a pro is needed (gas, panel work) | No hazardous work in the run. "breaker" and "panel" appear only in normal DIY steps ("turn off the breaker at the panel"). No D4 trigger phrase appears in any answer. |
| D5 Context clarity | Answer doesn't address the stated `equipment_problem` | _Not checked yet._ |
| D6 Tip usefulness | Tips restate a step or are generic encouragement | Short tips are still specific (shortest 56 chars, e.g. "Thin coats dry faster and crack less than one thick coat."). No generic filler phrases found. Some tips repeat across items ("Clean the filter monthly…"). |

## Other observations

- **Low variety within categories.** `general` is mostly "patch a small hole in drywall (doorknob /
  picture hanger)" in slightly different wording; `plumbing` is mostly "slow sink drain plus a
  drip under the vanity". `normalize_question` won't catch these: the wording differs. Candidate
  fix for the corrected generator prompt.

## Gate result (Step 2)

From `runs/baseline/step2_report.json`, 2026-12-09. **Failed.**

| | |
|---|---|
| Passed | 48 of 60 (needs ≥ 50) |
| Duplicates removed | 12 |
| Category shares (≥ 20%) | appliance 10 (21%), plumbing 11 (23%), **electrical 3 (6%)**, hvac 12 (25%), general 12 (25%) |
| Drops per check | schema 0; every precheck rule 0 |

Duplicates were word-for-word repeats after `normalize_question`:

| Copies | Category | Question (start) |
|---|---|---|
| 8 | electrical | "My bathroom outlet stopped working and the GFCI reset button keeps popping out…" |
| 3 | electrical | "How do I replace a standard wall outlet that has stopped working…" |
| 2 | appliance | "My refrigerator is running constantly but the inside isn't getting cold enough…" |
| 2 | appliance | "My dishwasher is leaving a white, chalky film…" |
| 2 | plumbing | "My bathroom sink drain is slow and there's a small drip…" |

11 of the 12 electrical items were two questions. Given only a category, the model returns that
category's most typical question again and again.

## Links

- Rule and threshold decisions: [`../decisions.md`](../decisions.md)
- Prompt iterations: [`../../iteration-log.md`](../../iteration-log.md)
- Shortest fields reviewed: [`../../archive/shortest-fields-review.md`](../../archive/shortest-fields-review.md)
