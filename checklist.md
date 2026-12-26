# Checklist

The working list for this project. The process it follows is in
[`docs/process-overview.md`](docs/process-overview.md). Current run: `gen-v1.1-baseline`.
The pipeline is the `src/diyqa` package, run with `uv run diyqa <command> --run <run>`.
`pipeline.ipynb` was only for getting familiar with the code; it isn't a deliverable.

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

## Move off the notebook

Phase A needs `analyze` and `judge` to run without the notebook.

- [x] Move your functions into the package, each with a test that runs its
      `exercises.check_*`: `src/diyqa/gate_checks.py` (`tests/test_gate_checks.py`) and
      `src/diyqa/metrics.py` (`tests/test_metrics.py`):
  - [x] `agreement`
  - [x] `pass_rates`
  - [x] `precheck`
  - [x] `normalize_question`
- [x] Wire the CLI commands to the package: `gate`, `label`, `judge`, `analyze`, `iterate`
      (`tests/test_cli.py`)
- [x] Check: `analyze --run gen-v1.1-baseline` reproduces the hand-label numbers (the
      notebook never saved metrics): human overall 57% (13 of 30 fail), D1 77%, D2 73%,
      D3–D6 100%

## Phase A: calibrate the judge

Goal: at least 80% agreement with my labels on every dimension.

- [x] **Judge**: judge `v1` labelled all 60 items (`step4_judge_labels.v1.jsonl`)
- [x] **Compare**:
  - [x] run `analyze` and note agreement per dimension on the `tune` labels (`iteration-log.md`, iteration 0)
- [x] **Read the disagreements**: written up per round (`docs/runs/`, `iteration-log.md`);
      the causes became rules D-013 to D-016
- [x] **Fix the judge prompt by hand**, one change per round: v2 to v10, each in its own file,
      run on the same items and logged in `iteration-log.md`
- [x] **Repeat** until every dimension is at least 80% on `tune`: yes with v10 (D6 98%)
- [x] **Confirm on holdout**: two fresh holdouts; the second gives the unbiased numbers.
      every dimension at or above 80% with v10 after label corrections (D6 unbiased 73%)
- [x] **Freeze the judge**: v10 is `config.TRUSTED_JUDGE` (D-017)

## Phase B: improve the generator

Goal: overall pass rate at least 80%, and failures down more than 80% from the baseline.

- [x] **Find the worst spot**: run `iterate b` and pick the lowest category × dimension
- [x] **Make one targeted change** in a new generator prompt file (e.g. `v2-...yaml`)
- [x] **Regenerate, gate and judge** a fresh run with the new prompt
- [x] **Measure before and after** against the baseline; log the hypothesis, metrics and
      keep/revert decision in `iteration-log.md`
- [x] **Repeat** until both targets hold (stopped after B9; both missed, see `docs/write-up.md`):
  - [ ] overall pass rate (all 6 dimensions pass) at least 80% (missed: 71–78%)
  - [ ] failure rate below 20% of the baseline's (e.g. 60% → under 12%) (missed: 92% → 21% pooled, 77% reduction)
- [x] **Label the final run**: at least 20 items by hand, and check that failures drop on my
      labels too, not only the judge's

## Wrap up (deliverables, brief lines 300–322)

- [x] Charts saved as PNG in `visualizations/`, with titles and labelled axes:
  - [x] per-dimension pass rate (judge), before and after
  - [x] segment heatmap (category or prompt version × dimension)
  - [x] human vs judge agreement per dimension
  - [x] category distribution vs benchmark
  - [x] before/after paired bars per dimension
- [x] Revised judge prompt and corrected generator prompt committed, with every change in
      `iteration-log.md`
- [x] Per-item trace records (`traces.<judge version>.jsonl`) for the baseline and final runs
- [x] Pipeline runs all 6 steps end to end from the CLI
- [x] README: how to run each step, how to read the results, and the final numbers
