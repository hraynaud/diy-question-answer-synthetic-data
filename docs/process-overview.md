# Process overview

Two things get optimised, in this order:

1. **The judge**: it should label items the way I do (Phase A).
2. **The generator prompt**: it should produce items that pass (Phase B).

The judge comes first because it scores every generator version in Phase B. An untrusted
judge makes any improvement unprovable.

## The six pipeline steps

The phases below reuse these steps. Each one is a CLI command of the `src/diyqa` package
(`uv run diyqa <command> --run <run>`). Outputs go to `runs/<run>/`, charts to
`visualizations/`.

| Step | What it does | Command | Output |
|---|---|---|---|
| 1 Generate | The generator prompt produces Q&A items, cycling through the 5 categories | `generate --prompt <version>` | `step1_generated.jsonl` |
| 2 Gate | Drops broken or obviously bad items, removes duplicates, checks the category split | `gate` | `step2_gate.jsonl`, `step2_report.json` |
| 3 Label | I label items pass/fail on the 6 dimensions | `label` | `step3_human_labels.jsonl` |
| 4 Judge | The LLM judge labels every item on the same 6 dimensions | `judge --judge <version>` | `step4_judge_labels.<version>.jsonl` |
| 5 Analyze | Pass rates and judge/human agreement by dimension and category, plus charts | `analyze` | `step5_metrics.<judge>.json`, `traces.<judge>.jsonl`, charts (one set per judge version) |
| 6 Iterate | Phase A (`iterate a`) or Phase B (`iterate b`): ranks what to fix next | `iterate a` / `iterate b` | entry in `iteration-log.md` |

---

## Setup: build the baseline (Steps 1–3)

1. **Generate.** A deliberately plain prompt, with the category as a parameter, produces 60
   Q&A items: 12 per category.
2. **Gate.** Code drops broken or obviously bad items (schema check, cheap per-dimension
   rules, duplicates) and checks that each category is at least 18% of what passes. Change a
   gate rule only if it rejects good items. If the batch fails, change the prompt and
   regenerate.
3. **Freeze the baseline.** The prompt version that passes the gate is the baseline. Don't
   edit it again: every later change goes in a new version file. The baseline should fail at
   least 15% of the time, so there's something to improve.
4. **Label.** I mark at least 20 items pass or fail on all 6 dimensions. The brief's
   definitions are the starting point, and my reading of the data sharpens them.
5. **Record why.** Each kind of record has its own place:
   - **Observations** (what I saw in this run) go in `docs/runs/<run>.md`, e.g. "7/30 fail D1,
     mostly unexplained terms".
   - **Decisions** (rules that hold across runs) go in `docs/decisions.md`, e.g. "an
     unexplained technical term fails D1".
   - **Prompt changes** (hypothesis, before/after, keep or revert) go in `iteration-log.md`,
     added in Phases A and B.

   These are inputs for me, not for the judge: no code reads them.

## Phase A: calibrate the judge (Steps 4–6)

Goal: the judge agrees with me.

1. **Judge.** The LLM judge labels every item on the same 6 dimensions, using its own prompt
   and structured output.
2. **Compare.** For each dimension, measure how often the judge and I give the same label.
3. **Read the disagreements.** For each item we disagree on, find the reason: a vague rubric,
   a missing example, an edge case.
4. **Fix the judge prompt by hand.** The judge reads only its prompt
   (`prompts/judge/<version>.yaml`) and the item it's scoring, so everything it should know
   has to be written into that prompt:
   - turn decisions into rubric lines, e.g. "If the answer relies on a technical term without
     saying what it is, what it looks like or where to find it, D1 = 0";
   - take short pass/fail examples for edge cases from the run notes;
   - change one thing at a time, in a new version file (`v2.yaml`), re-run the judge on the
     same items, and log the change in `iteration-log.md`.
5. **Repeat** until agreement is at least 80% on **every** dimension.
6. **Confirm on held-out labels.** Tune against my `tune` labels, then check that agreement
   also holds on the `holdout` labels the judge was never tuned on.

Agreement measures the judge, not the items. If the judge and I both fail every item,
agreement is 100% and the pass rate is 0%.

## Phase B: improve the generator (Steps 1, 2, 4, 5, 6; Step 3 on the final run)

Goal: generated items pass. The trusted judge scores each round, so rounds need no hand
labelling. The final corrected run does: the improvement has to show in my labels too.

1. **Find the worst spot.** Rank category × dimension by pass rate and pick the lowest.
2. **Make one targeted change** to the generator prompt, in a new version file (e.g. "explain
   any technical term the homeowner must act on").
3. **Regenerate fresh items**, run them through the gate, and have the judge label them.
4. **Measure before and after** against the baseline, and log the hypothesis, the metrics and
   the decision in `iteration-log.md`.
5. **Repeat** until both of these hold:
   - the overall pass rate (all 6 dimensions pass) is at least 80%;
   - failures are down more than 80% from the baseline (a 60% baseline failure rate must drop
     below 12%).
6. **Label the final run.** I label at least 20 items of the corrected run (Step 3), so the
   before/after comparison holds for my labels as well as the judge's.
