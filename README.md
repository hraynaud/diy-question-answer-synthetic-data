# DIY repair Q&A: synthetic data with a calibrated judge

The pipeline generates DIY repair Q&A with one model, gates it, labels it by hand and with an LLM
judge on six pass/fail dimensions, calibrates the judge against the hand labels, then improves the
generator prompt against the judge. The results and what they mean are in `docs/write-up.md`.

The original project brief isn't in this repo. Notes that cite `project-description.md` by line
refer to it.

## Results

| | Baseline (`v1.1`) | Corrected (`v8` and `v9`, 3 runs pooled) |
|---|---|---|
| Failure rate, judge v11 | 92% (55 of 60) | 21% (38 of 178) |
| Failure rate, human labels | 93% (56 of 60) | 23% (7 of 30) |
| Median words per item | 420 | 573 on `v9` (924 on `v8`) |

- **Reduction:** 77%, against the brief's 80%. One 60-item run varies by about ±8 points, so the
  pooled figure is the one to read.
- **Judge agreement:** the judge agrees with the human labels on at least 82% of items on every
  dimension on the baseline. On the blind final run it agreed on 65% for D1 (answer
  completeness).
- **What the eval checks:** whether an answer is consistent and can be followed as written, not
  whether the fix works on real hardware. See the write-up's limitations.

## Setup

```bash
uv sync
export ANTHROPIC_API_KEY=...   # models are set in src/diyqa/config.py
uv run pytest
```

Models: the generator runs on Haiku 5.5 and the judge on Sonnet 5.5. They're kept as different
models so the judge doesn't grade its own output.

## Run the pipeline

Each step reads the files the previous step wrote under `runs/<run>/`. Steps 1 and 4 call the
API; the others run locally.

| Step | Command | Writes |
|---|---|---|
| 1 Generate | `uv run diyqa generate --run <run> --prompt v9-concise` | `step1_generated.jsonl` |
| 2 Gate | `uv run diyqa gate --run <run>` | `step2_gate.jsonl`, `step2_report.json` |
| 3 Human labels | `uv run diyqa label --run <run> --target 20 --split holdout` | `step3_human_labels.jsonl` |
| 4 LLM judge | `uv run diyqa judge --run <run>` | `step4_judge_labels.v11.jsonl` |
| 5 Analyze | `uv run diyqa analyze --run <run> --compare-to gen-v1.1-baseline` | `step5_metrics.v11.json`, `traces.v11.jsonl`, `visualizations/<run>-*.png` |
| 6 Iterate | `uv run diyqa iterate a --run <run>` (judge) or `iterate b` (generator) | Prints only: `a` lists dimensions by holdout agreement, `b` lists categories by pass rate, lowest first. Record the change in `iteration-log.md` |

Notes on the commands:
- **Defaults.** `--prompt` defaults to `v1-baseline` and `--judge` to `v11`, the calibrated
  judge.
- **Label before judging.** That keeps the human labels blind: the labelling CLI shows items in
  shuffled order and never shows judge scores.
- **`--split`.** Without it, labels are split into tune and holdout by trace id. Change the judge
  only from tune disagreements.
- **Reruns append.** `generate` adds to an existing run file rather than replacing it. To redo a
  run, move the old file aside first.

## Reading the results

`analyze` prints, for each of the six dimensions:
- the pass rate, from the judge and from the human labels;
- human/judge agreement on the tune and holdout splits;
- human/judge agreement per category, over all human labels;
- "fails caught" and "passes kept". These matter when almost everything passes: then high
  agreement can hide a judge that catches none of the fails.

With `--compare-to` it also prints the failure rate before and after, and whether the 80%
reduction is met.

`traces.<judge>.jsonl` joins steps 1–4 for each item: the generated item, its gate result, the
human labels and the judge's labels with reasons. Use it to audit any single label.

The charts in `visualizations/` are, per run and judge version:

| File | Shows |
|---|---|
| `*-pass-rates.png` | Pass rate per dimension, judge and human |
| `*-segment-heatmap.png` | Pass rate by category × dimension: where to aim the next prompt change |
| `*-agreement.png` | Human/judge agreement per dimension |
| `*-before-after.png` | Paired bars per dimension against the compared run |
| `*-distribution.png` | Category counts against the benchmark |

## Layout

| Path | Holds |
|---|---|
| `src/diyqa/` | The package: `schemas.py` (Pydantic models), one `step*.py` per step, `cli.py` |
| `prompts/generator/`, `prompts/judge/` | Versioned prompt templates, one file per change. Kept: `generator/v9-concise.yaml`, `judge/v11.yaml` |
| `runs/gen-v1.1-baseline/` | Baseline run, with 60 human labels and every judge version's labels |
| `runs/gen-v8-final/` | Blind final run of the `v8` prompt, with 20 human labels |
| `runs/gen-v9-concise/` | Run of the kept `v9` prompt, with 10 human labels |
| `visualizations/` | Chart PNGs |
| `iteration-log.md` | Every prompt change, with its hypothesis, result and decision |
| `docs/decisions.md` | The labelling rules, D-001 to D-019 |
| `docs/write-up.md` | Results, limitations and lessons |

`pipeline.ipynb` was used to learn the code; the CLI is the maintained way to run the pipeline.
