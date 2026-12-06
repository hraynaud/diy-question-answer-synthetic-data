# Pipeline notebook: design

Date: 2026-12-06 · Status: draft for owner approval
Brief: `project-description.md`. Scaffold: `src/diyqa/` (schemas, prompt loader, config, step stubs, CLI; 13 tests pass).

## Intent

The owner wants to understand each of the six pipeline steps by building and running it interactively, before the full program exists. The notebook is a learning workspace that grows into the deliverable: the logic ends up in `src/diyqa/`, which is the program the brief asks for, and the notebook ends as a thin layer over it.

The course teaches building eval-maintained LLM products. The parts that carry that lesson are written by the owner. The plumbing is written by Claude.

## Goals

| # | Goal |
|---|---|
| G1 | One notebook, `pipeline.ipynb`, with a section per step (1–6) that runs top to bottom |
| G2 | Each section reads the previous step's files from `runs/<run>/` and writes its own, so after a kernel restart any section can run alone |
| G3 | Wherever it's the owner's turn: a short explanation, an empty function or prompt file to fill in, and a **check cell** that runs it on worked examples and prints pass/fail per example |
| G4 | Plumbing lives in `src/diyqa/` with pytest tests; the notebook imports it |
| G5 | When an owner-written piece works, it moves into `src/diyqa/` and the notebook imports it (the "graduate" step) |
| G6 | At the end, the brief's deliverables come out of the package and the CLI, not only the notebook |

## Non-goals

- The full CLI polish, README and final report: they come after the notebook, from the same package.
- Bonus challenges from the brief.
- Writing the owner's pieces for them. Claude can give hints or review on request, but the empty functions stay empty until the owner fills them.

## Anti-goals

- Logic that exists only in notebook cells by the end: it can't be tested and drifts from the program.
- Check cells that only test the happy path: each one includes at least one case designed to fail a naive implementation.
- A run that silently uses stale files from an earlier run (every section prints which run and which prompt version it read).

## Constraints

- Python ≥ 3.12, uv; existing dependencies (pydantic, instructor, pandas, matplotlib, seaborn, datasets), plus `ipykernel` as a dev dependency.
- The owner runs the notebook in **VS Code** (owner, 2026-12-06; the Jupyter extension is installed), with the project's `.venv` as the kernel.
- The model API key comes from the owner's environment (`ANTHROPIC_API_KEY`, or the key for whichever provider is configured). The notebook checks that it is present and never prints it.
- No model calls in tests: plumbing tests use a fake client.

## Approaches

| | Approach | Trade-off | |
|---|---|---|---|
| A | One notebook, a section per step, reading and writing run files | Reads top to bottom as one story; any section reruns alone from files. Long, and step 6 sends you back to sections 1–5 | **picked by the owner** |
| B | One notebook per step | Short and focused; rerunning one step is one file. Six files to keep in sync; breaks reading top to bottom | no |
| C | Everything inline in the notebook, extracted later | Fastest to start; logic drifts and the end becomes a rewrite | ruled out |

Split of work: **the mix**, picked by the owner over "owner writes everything" and "Claude writes everything".

Human labels: **a holdout**, picked by the owner (2026-12-06) over labeling only the brief's minimum of 20. Phase A tunes the judge prompt on one part of the human labels and reports agreement on the held-back part, which the judge prompt never saw, so the 80% target isn't met by tuning on the test.

## Who writes what

| Step | Owner writes (the lesson) | Claude writes (plumbing, tested) |
|---|---|---|
| 1 Generate | the baseline generator prompt (`prompts/generator/v1-baseline.yaml`; the scaffold's draft is a starting point the owner may rewrite). It must be plain enough that the baseline fails at least 15% of the time | category round-robin, Instructor calls with retries and backoff, the Step 1 log (prompt variant, category, timestamp, model, raw response), failure-tolerant loop |
| 2 Gate | `precheck(item) -> dict[check, bool]`: the cheap rule checks for the six dimensions; `normalize_question(q)` for dedup | schema validation, dedup using `normalize_question`, category shares, gate report |
| 3 Label | the labels themselves (about 30 items per run: ~20 tune, ~10 holdout) | the labeling loop (`input()` per dimension, resumable, writes label records); the holdout split (random, fixed seed, assigned when an item is labeled and never reshuffled); the same function backs the CLI later |
| 4 Judge | the judge prompt (`prompts/judge/v1.yaml` onwards) | judge calls with structured output and more effort than the generator (the models no longer accept temperature; see the call below); label records with prompt version |
| 5 Analyze | `pass_rates(labels, by)` and `agreement(human, judge)` per dimension and per segment; agreement reported for tune and holdout separately | joining Steps 1–4 into trace records; the five charts; metrics JSON |
| 6 Iterate | reading the heatmap and agreement table, choosing the change, the new prompt versions, the iteration log entries (hypothesis, decision) | worst-segment ranking helper, improvement ratio, a "rerun steps 1–5 with prompt vX" helper, before/after charts |

## Notebook layout

```
pipeline.ipynb
  0  Setup: run name, generator and judge versions, key check, settings shown
  1  Generate      → runs/<run>/step1_generated.jsonl
  2  Gate          ✍ precheck, normalize_question  ✔ check cells  → step2_gate.jsonl, step2_report.json
  3  Label         ✍ (you label)                                   → step3_human_labels.jsonl
  4  Judge         ✍ judge prompt                                  → step4_judge_labels.jsonl
  5  Analyze       ✍ pass_rates, agreement  ✔ check cells          → step5_metrics.json, traces.jsonl, visualizations/*.png
  6A Calibrate judge: agreement table → new judge version → rerun section 4–5 on the same items
  6B Fix generator: heatmap → worst segment × dimension → new generator version → new run, sections 1–5
```

✍ = owner's turn; ✔ = check cell.

## Check cells

A check cell calls the owner's function on hand-made examples with known answers and prints one line per example:

```
precheck — 6 of 7 pass
  ✔ good item passes every check
  ✔ "Be careful" safety text fails D2
  ✘ 79-character safety text should fail D2 (got pass)
  ...
```

The worked examples live in `src/diyqa/exercises.py` (with the expected answers), so the same cases also run under pytest once a piece moves into the package.

## Claude's calls (owner to check)

| Call | Why |
|---|---|
| Labeling in the notebook uses `input()`, not widgets | works in Jupyter and VS Code without extensions; the same loop becomes the CLI |
| Benchmark: if the Hugging Face name stays unknown, the distribution check and chart use the brief's stated counts (1,000 per category, 20% each) | the brief gives the exact distribution; loading the dataset adds nothing to the check itself. Load it when the name is known |
| Models: generator `anthropic/claude-haiku-5-5` at 0.9, judge `anthropic/claude-sonnet-5-5` at 0.0 (from the scaffold), changeable in `config.py` | a stronger judge than the generator; any Instructor provider works |
| Temperature (changed 2026-12-06, after the final review): Haiku 5.5 and Sonnet 5.5 reject a non-default temperature, so the brief's "judge at a lower temperature" can't be set. The judge gets effort `high` and the generator `medium` (`Settings.generator_effort` / `judge_effort`); the judge's consistency comes from the rubric and structured output, and can be measured by judging the same items twice | the brief's requirement predates these models; this is the nearest knob they take. The owner can override it, or use an older model that still accepts temperature |
| Run names: `baseline`, then `gen-v2`, `gen-v3`… for generator versions; judge versions rerun inside the same run | matches "re-run Step 4 on the same items" for Phase A |
| Label about 30 items per run, about a third held back | the owner chose a holdout; 30 keeps the extra labeling to ~10 items per run. The Phase A target (≥ 80% per dimension) is judged on the holdout |
| One generation call per item | simpler retries and logging than batching; ~60 calls per run is cheap |
| Gate failure: section 2 reports which batch check failed; a plumbing helper tops up a short category (`generate N more for category X`) and re-gates. A low gate pass rate is the owner's cue to revise the prompt and regenerate | the brief's "iterate the prompt or category weighting and regenerate"; topping up keeps the run at ≥ 50 gated items without regenerating everything |
| Steps 3–6 read only gate-passed items | the brief: "only items that clear Step 2 proceed" |
| Judge labels are stored one file per judge version (`step4_judge_labels.<version>.jsonl`); each record also carries the version | Phase A reruns the judge on the same items; nothing is overwritten, and every section prints the version it read |
| The corrected run (6B) is labeled by the owner too (≥ 20 items) and judged with the calibrated judge version | the brief requires before/after for both the human and the judge labels |
| Before/after compares two run folders (`baseline` and the corrected run) | each run is self-contained |
| `prompts/judge/v1.yaml` and `prompts/generator/v1-baseline.yaml` are the scaffold's drafts: the owner rewrites them as they see fit before the first run | they are the owner's pieces; the drafts only show the file format |
| Plumbing tests use reference versions of the owner's functions kept in `tests/reference.py`; the notebook and the package never import them. The owner can avoid opening that file | the plumbing must be tested before the owner's pieces exist; the reference versions are a spoiler only if read |
| `traces.jsonl` includes the human label and per-dimension agreement where the item was labeled | the brief's trace record lists both; "except human labeling" is read as "only for labeled items" |

## Left to the builder

Exact module split for the plumbing, test layout, chart styling within the brief's rules, how the trace record is joined, retry and backoff numbers, and the wording of section explanations.
