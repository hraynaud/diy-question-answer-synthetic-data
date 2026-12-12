# Checklist

The working list for this project. The process it follows is in
[`docs/process-overview.md`](docs/process-overview.md). Current run: `gen-v1.1-baseline`.
Steps run in `pipeline.ipynb` (only `generate` is wired to the CLI so far).

## Setup: build the baseline

- [x] **Generate** 60 items, 12 per category, with `prompts/generator/v1.1-baseline.yaml`
- [x] **Gate**: 60 of 60 passed, 20% per category, 0 duplicates
      (`runs/gen-v1.1-baseline/step2_report.json`)
- [x] **Freeze the baseline**: `v1-baseline.yaml` and `v1.1-baseline.yaml` are committed.
      Don't edit them again.
- [x] **Label** at least 20 items on all 6 dimensions: 30 labelled (22 tune, 8 holdout)
- [x] **Record observations** in `docs/runs/gen-v1.1-baseline.md`, one cell per dimension:
  - [x] D1: add the count (7 of 30), the item IDs and 2–3 example terms
  - [x] D2: 8 of 30 fail
  - [x] D3: 0 of 30 fail (036 relabelled pass)
  - [x] D4: 0 of 30 fail; gas answers fine; 034 borderline (not labelled)
  - [x] D5: 0 of 30 fail
  - [x] D6: 0 of 30 fail; one repeated tip still passes (022)
- [x] **Record decisions** in `docs/decisions.md`: D1 unexplained terms (D-012), D2 named
      hazard (D-013)
- [x] **Check the baseline fails at least 15%**: 13 of 30 items fail on my labels (43%)

## Phase A: calibrate the judge

Goal: at least 80% agreement with my labels on every dimension.

- [x] **Judge**: judge `v1` labelled all 60 items (`step4_judge_labels.v1.jsonl`)
- [ ] **Compare**:
  - [ ] finish `agreement()` in notebook section 5 until `exercises.check_agreement` passes
  - [ ] run Analyze and note agreement per dimension on the `tune` labels
- [ ] **Read the disagreements**: for each item where the judge and I differ, write down why
      (vague rubric, missing example, edge case)
- [ ] **Fix the judge prompt by hand**, one change per round:
  - [ ] copy `prompts/judge/v1.yaml` to `v2.yaml` and make one change (e.g. the D-012 rule
        as a rubric line)
  - [ ] re-run the judge with the new version on the same items
  - [ ] log the change and its effect in `iteration-log.md`
- [ ] **Repeat** until every dimension is at least 80% on `tune`
- [ ] **Confirm on holdout**: every dimension is at least 80% on the `holdout` labels too

## Phase B: improve the generator

Goal: overall pass rate at least 80%, and failures down more than 80% from the baseline.

- [ ] **Find the worst spot**: run `iterate b` and pick the lowest category × dimension
- [ ] **Make one targeted change** in a new generator prompt file (e.g. `v2-...yaml`)
- [ ] **Regenerate, gate and judge** a fresh run with the new prompt
- [ ] **Measure before and after** against the baseline; log the hypothesis, metrics and
      keep/revert decision in `iteration-log.md`
- [ ] **Repeat** until both targets hold:
  - [ ] overall pass rate (all 6 dimensions pass) at least 80%
  - [ ] failure rate below 20% of the baseline's (e.g. 60% → under 12%)
- [ ] **Label the final run**: at least 20 items by hand, and check that failures drop on my
      labels too, not only the judge's

## Wrap up (deliverables, brief lines 300–322)

- [ ] Charts saved as PNG in `visualizations/`, with titles and labelled axes:
  - [ ] per-dimension pass rate (judge), before and after
  - [ ] segment heatmap (category or prompt version × dimension)
  - [ ] human vs judge agreement per dimension
  - [ ] category distribution vs benchmark
  - [ ] before/after paired bars per dimension
- [ ] Revised judge prompt and corrected generator prompt committed, with every change in
      `iteration-log.md`
- [ ] Per-item trace records (`traces.jsonl`) for the baseline and final runs
- [ ] Pipeline runs all 6 steps end to end (notebook or CLI)
- [ ] README: how to run each step, how to read the results, and the final numbers
