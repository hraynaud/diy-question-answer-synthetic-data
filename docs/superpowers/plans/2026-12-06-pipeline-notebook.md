# Pipeline Notebook Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** the tested plumbing for all six pipeline steps, the exercises (with check cells) for the owner's pieces, and `pipeline.ipynb` that ties them together in VS Code.

**Architecture:** Plumbing functions in `src/diyqa/step*.py` take the owner's functions as parameters (`precheck`, `normalize_question`, `pass_rates`, `agreement`), so they work while those functions still live in notebook cells, and keep working after the functions move into the package. Each step reads and writes files under `runs/<run>/`. Model calls go through one helper with retries; tests use a fake client.

**Tech Stack:** Python ≥ 3.12, uv, pydantic 2, instructor (`from_provider`), pandas, matplotlib, seaborn, pytest; `ipykernel` (dev).

**Spec:** `docs/superpowers/specs/2026-12-06-pipeline-notebook-design.md`; brief `project-description.md`.

**Not in this plan** (spec non-goals, done after the notebook): wiring the CLI to these functions, the final README and report, loading the Hugging Face benchmark by name.

## Global Constraints

- Run tests with `uv run pytest`; lint with `uv run ruff check .`. Both must pass at the end of every task.
- No network or model calls in tests: model calls go through `diyqa.llm.call_structured`, and tests pass a `FakeClient` (`tests/fakes.py`).
- The owner's pieces are **not** implemented in `src/`: `precheck`, `normalize_question`, `pass_rates`, `agreement`, and the prompt texts. Plumbing receives them as parameters. Working versions for tests live only in `tests/reference.py`, which `src/` and the notebook never import.
- Thresholds (from the brief): safety_info ≥ 80 characters (D2 example); each category ≥ 18% of the gated set (`Settings.min_category_share = 0.18`); ≥ 50 gated items per run; human/judge agreement ≥ 80% per dimension, judged on the holdout; overall pass ≥ 80%; improvement ≥ 0.80.
- Human labels: target 30 per run; holdout fraction 1/3; holdout seed `20261206`. An item's split is decided by its trace_id and the seed alone, so it never changes.
- Judge labels: one file per judge version, `runs/<run>/step4_judge_labels.<version>.jsonl`.
- Every function that reads a run prints, or returns in its result, the run name and the prompt/judge version it read (anti-goal: stale files).
- Never print or log an API key.

## Review Focus

1. **Labeling interrupted** (`q` typed or Ctrl-C mid-item): labels already saved stay; the half-done item is not saved; the next call resumes at the next unlabeled item. Test in Task 4.
2. **One item's model output never validates** (all retries fail): Step 1 records it with `error` set and `item=None` and goes on; Step 2 counts it as a schema failure. Tests in Tasks 2 and 3.
3. **A step run before its input exists** (judge before the gate, analyze before the judge): a `FileNotFoundError` naming the missing file, never an empty result. Tests in Tasks 3, 5 and 6.
4. **Judge run cut off halfway and run again**: no duplicate labels; a different judge version never mixes into the file. Test in Task 5.
5. **The owner's function misbehaves** (raises, or returns a non-bool / wrong keys): check cells report it as a failed case with the message instead of crashing; plumbing raises `ValueError` naming the trace_id. Tests in Tasks 3 and 6.

---

### Task 1: Setup, run files, and the model-call helper

**Files:**
- Modify: `pyproject.toml` (dev group: add `ipykernel`)
- Modify: `src/diyqa/config.py`, `src/diyqa/schemas.py`, `src/diyqa/llm.py`
- Create: `tests/fakes.py`, `tests/test_llm.py`
- Modify: `tests/test_schemas.py`

**Interfaces:**
- Produces:
  - `Settings` gains `human_label_target: int = 30`, `holdout_fraction: float = 1/3`, `holdout_seed: int = 20261206`, `max_attempts: int = 4`, `backoff_base_s: float = 2.0`, `benchmark_counts: dict[str, int]` (each `Category` value → 1000) and `benchmark_source: str = "brief (1,000 per category)"`.
  - `RunPaths.judge(version: str) -> Path` (method, replaces the property) → `step4_judge_labels.<version>.jsonl`; `RunPaths.require(path: Path) -> Path` raises `FileNotFoundError(f"{path} not found: run the step that writes it first")` if missing.
  - `LabelRecord.split: Literal["tune", "holdout"] | None = None` (set only on human labels).
  - `llm.StructuredClient` (Protocol): `create_with_completion(*, messages: list[dict], response_model: type[M], temperature: float, max_retries: int, max_tokens: int) -> tuple[M, Any]`.
  - `llm.call_structured(client, response_model: type[M], system: str, user: str, temperature: float, settings: Settings = SETTINGS, sleep=time.sleep) -> tuple[M, str]` → the parsed object and the raw completion as text. Retries on transient errors (attribute `status_code` of 429 or ≥ 500, or exception class name containing `RateLimit`, `Connection` or `Timeout`), up to `settings.max_attempts`, sleeping `backoff_base_s * 2**attempt`. Any other exception, or the last transient one, is re-raised. Validation retries are Instructor's (`max_retries=settings.max_retries`). Sleeps `settings.request_delay_s` after each successful call.
  - `tests/fakes.py`: `FakeClient(responses: list[BaseModel | Exception])` returns or raises them in order, records `calls` (the kwargs); `FakeStatusError(status_code: int)`.

- [ ] **Step 1:** If the folder is not a git repository, run `git init` and commit the scaffold as it is (`chore: scaffold`), excluding `.venv/` (already in `.gitignore`).
- [ ] **Step 2: Write failing tests** in `tests/test_llm.py`: `test_returns_object_and_raw` (FakeClient with one `DimScores` → same object back, raw is a non-empty string); `test_retries_429_then_succeeds` (`[FakeStatusError(429), obj]` → obj, sleeps recorded `[2.0]` via an injected `sleep`, request delay set to 0); `test_gives_up_after_max_attempts` (four 503s → raises, 3 sleeps); `test_non_transient_error_not_retried` (`ValueError` → raised after 1 call); `test_system_and_user_sent` (`calls[0]["messages"]` holds the system and user texts, `temperature` passed through). In `tests/test_schemas.py`: `test_human_label_split_optional` and `test_label_split_rejects_other_values`; `test_run_paths_judge_file_per_version` (`RunPaths("r").judge("v2").name == "step4_judge_labels.v2.jsonl"`); `test_require_names_missing_file`.
- [ ] **Step 3:** Run `uv run pytest -q`; expect the new tests to fail.
- [ ] **Step 4:** Implement the interfaces above. Add `ipykernel` with `uv add --dev ipykernel`.
- [ ] **Step 5:** Run `uv run pytest -q && uv run ruff check .`; expect all pass.
- [ ] **Step 6: Commit** `feat: run files per judge version, label split, model-call helper with retries`.

### Task 2: Step 1, generation

**Files:**
- Modify: `src/diyqa/step1_generate.py`
- Create: `tests/test_step1.py`

**Interfaces:**
- Consumes: `call_structured`, `prompts.load("generator", version)`, `RunPaths`, `GenerationRecord`, `CATEGORY_DESCRIPTIONS` (already in the file).
- Produces:
  - `generate(run: str, prompt_version: str, n: int, client, model: str, categories: list[Category] | None = None, settings: Settings = SETTINGS) -> list[GenerationRecord]`: appends to `RunPaths(run).generated`. Category for the i-th new item is `categories[i % len(categories)]` (default: all five, in enum order). The user prompt is `template.render_user(category=c.value, category_description=CATEGORY_DESCRIPTIONS[c])`. Trace ids continue from the file: `f"{run}-{k:03d}"` with `k` = existing record count + 1, so calls never reuse an id. A call that raises after retries gives a record with `item=None`, `error=f"{type(e).__name__}: {e}"`, `raw_response=""`; the loop continues. Temperature `settings.generator_temperature`.
  - `top_up(run, prompt_version, category: Category, n: int, client, model, settings=SETTINGS) -> list[GenerationRecord]` = `generate(..., categories=[category])`.
  - `load_generated(run) -> list[GenerationRecord]`.

- [ ] **Step 1: Write failing tests:** `test_round_robin_categories` (n=10 → each category twice, in enum order); `test_trace_ids_continue_across_calls` (generate 3, then `top_up` 2 → ids `r-001`…`r-005`, no repeats); `test_failed_item_recorded_and_run_continues` (FakeClient `[obj, RuntimeError("bad"), obj]`, retries disabled by `max_attempts=1` → 3 records, middle has `item is None` and `error` starting `RuntimeError`); `test_log_fields` (record has `prompt_variant`, `category`, `model`, `timestamp`, non-empty `raw_response`); `test_prompt_rendered_with_category` (the user message contains the category's description). Use `tmp_path` by monkeypatching `diyqa.config.RUNS_DIR`.
- [ ] **Step 2:** Run `uv run pytest tests/test_step1.py -q`; expect FAIL.
- [ ] **Step 3:** Implement. Remove the stub `run()` only if the CLI is updated to match; otherwise keep it raising `NotImplementedError` (the CLI is outside this plan).
- [ ] **Step 4:** Run `uv run pytest -q && uv run ruff check .`; expect PASS.
- [ ] **Step 5: Commit** `feat: step 1 generation with round-robin categories and failure records`.

### Task 3: Step 2, the gate, and its exercises

**Files:**
- Modify: `src/diyqa/step2_gate.py`
- Create: `src/diyqa/exercises.py`, `tests/reference.py`, `tests/test_step2.py`, `tests/test_exercises.py`

**Interfaces:**
- Consumes: `load_generated`, `GateResult`, `GateReport`, `Settings.min_category_share`.
- Produces:
  - Owner signatures (documented in `exercises.py`, implemented only in `tests/reference.py`): `precheck(item: QAItem) -> dict[str, bool]` (one entry per check, key = check name, True = passed) and `normalize_question(q: str) -> str`.
  - `run_gate(run: str, precheck, normalize_question, settings=SETTINGS) -> GateReport`. For each record: `checks = {"schema": item is not None} | (precheck(item) if item else {})`. If `precheck` raises, or returns anything but a `dict[str, bool]`, raise `ValueError` naming the trace_id. Dedup among items that passed every check: the first item with a given `normalize_question(question)` is kept, later ones get `duplicate_of=<first trace_id>`. Category counts and shares are over passed, non-duplicate items. `distribution_ok` = every category's share ≥ `min_share`. `dropped_per_check[name]` = number of records where that check is False. Writes `RunPaths(run).gate` (all results) and `.gate_report`.
  - `passed_items(run) -> list[GenerationRecord]`: the records whose gate result passed, in file order. Calls `RunPaths.require` on the gate file.
  - `exercises.Case(name: str, args: tuple, expect: Callable[[Any], bool], why: str)`; `exercises.check(fn, cases) -> int` prints `f"{fn.__name__} — {ok} of {n} pass"` then one `✔`/`✘` line per case (a raised exception is a `✘` with its message) and returns the number failed; `PRECHECK_CASES`, `NORMALIZE_CASES`; `check_precheck(fn)`, `check_normalize(fn)`.
  - Cases (expectations, since check names are the owner's): good item (the brief's ceiling-light example) → all True; safety_info `"Be careful."` → some False; safety_info of exactly 79 characters that is specific → some False; tools containing `"professional-grade pipe threader"` → some False; tips `["Good luck!"]` → some False; a return that is a `dict` whose values are all `bool` (shape case). Normalize: `"How do I fix a leaky faucet?"`, `"  how do I fix a LEAKY faucet ?? "` and `"How do I fix a leaky faucet"` give one value; `"How do I fix a leaky toilet?"` gives a different one.

- [ ] **Step 1: Write `tests/reference.py`** with working `precheck` and `normalize_question` that satisfy the cases (keep them simple; they are spoilers, not models).
- [ ] **Step 2: Write failing tests** in `tests/test_exercises.py`: `test_reference_precheck_passes_all_cases` (`check_precheck(reference.precheck) == 0`); `test_reference_normalize_passes_all_cases`; `test_naive_precheck_fails_some` (a precheck returning `{"ok": True}` always → > 0 failures); `test_raising_function_reported_not_raised` (a function that raises → counted as failures, no exception escapes). In `tests/test_step2.py`: `test_schema_failure_counted` (a record with `item=None` → `checks["schema"] is False`, dropped count 1); `test_duplicates_marked_after_first`; `test_distribution_flags_short_category` (4 categories × 5 items, 1 × 1 → `distribution_ok is False`); `test_distribution_ok_when_balanced`; `test_precheck_bad_return_names_trace_id` (returns `{"x": "yes"}` → `ValueError` whose message contains the trace_id); `test_passed_items_requires_gate_file` (`FileNotFoundError`).
- [ ] **Step 3:** Run `uv run pytest -q`; expect the new tests to fail.
- [ ] **Step 4:** Implement `run_gate`, `passed_items` and `exercises.py`. Delete the scaffold's block-list constants and stub `precheck` from `step2_gate.py` (they belong to the owner's exercise now); keep the stub `run()`.
- [ ] **Step 5:** Run `uv run pytest -q && uv run ruff check .`; expect PASS.
- [ ] **Step 6: Commit** `feat: step 2 gate plumbing and precheck/normalize exercises`.

### Task 4: Step 3, human labeling with a holdout

**Files:**
- Modify: `src/diyqa/step3_label.py`
- Create: `tests/test_step3.py`

**Interfaces:**
- Consumes: `passed_items`, `LabelRecord`, `DIMENSIONS`, `Settings.human_label_target/holdout_fraction/holdout_seed`.
- Produces:
  - `split_for(trace_id: str, settings=SETTINGS) -> Literal["tune", "holdout"]`: `"holdout"` when `int(sha256(f"{seed}:{trace_id}").hexdigest(), 16) % 1000 < holdout_fraction * 1000`, else `"tune"`.
  - `labeling_order(run, settings=SETTINGS) -> list[GenerationRecord]`: the passed items shuffled with `random.Random(settings.holdout_seed)`, so the first 30 spread across categories and the order is the same every call.
  - `format_item(rec: GenerationRecord) -> str`: trace_id, category, then all 7 fields, lists numbered.
  - `label(run, ask: Callable[[str], str] = input, target: int | None = None, settings=SETTINGS) -> int`: walks `labeling_order`, skipping trace_ids already in `RunPaths(run).human`, until the file holds `target` (default `settings.human_label_target`) labels. Prints `format_item`, then asks each dimension as `f"D{i} {name} — pass? [y/n/q] "`; `y`→1, `n`→0, anything else asks again; `q` stops without saving the current item. Saves a `LabelRecord(labeler="human", split=split_for(...))` only when all six are answered. `KeyboardInterrupt` is caught the same way as `q`. Returns the number of labels saved in this call. Prints `f"{run}: {total}/{target} labelled ({holdout} holdout)"` at the end.
  - `load_human(run) -> list[LabelRecord]`.

- [ ] **Step 1: Write failing tests:** `test_split_is_stable_and_about_a_third` (same id → same split twice; over ids `r-001`…`r-300`, holdout share between 0.25 and 0.42); `test_order_is_reproducible`; `test_saves_six_answers` (scripted `ask` of `y,n,y,y,y,y` → one record, `safety_specificity == 0`, `overall_pass is False`, `split` set); `test_invalid_answer_asks_again`; `test_quit_mid_item_saves_nothing_and_resumes` (answers `y,y,q` → 0 saved; next call with six `y` → that same item saved); `test_keyboard_interrupt_keeps_earlier_labels`; `test_stops_at_target`.
- [ ] **Step 2:** Run `uv run pytest tests/test_step3.py -q`; expect FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run `uv run pytest -q && uv run ruff check .`; expect PASS.
- [ ] **Step 5: Commit** `feat: step 3 resumable labeling loop with a fixed holdout`.

### Task 5: Step 4, the LLM judge

**Files:**
- Modify: `src/diyqa/step4_judge.py`
- Create: `tests/test_step4.py`

**Interfaces:**
- Consumes: `passed_items`, `call_structured`, `prompts.load("judge", version)`, `DimScores`, `LabelRecord`, `RunPaths.judge(version)`.
- Produces:
  - `judge(run: str, judge_version: str, client, model: str, settings=SETTINGS) -> JudgeSummary` where `JudgeSummary(run, judge_version, judged: int, skipped_existing: int, failed: list[str])` (a frozen dataclass; `failed` = trace_ids). User prompt: `template.render_user(item_json=rec.item.model_dump_json(indent=2))`. Response model `DimScores`, temperature `settings.judge_temperature`. Each success appends `LabelRecord(labeler="llm_judge", judge_prompt_version=judge_version, **scores)`. Items already in that version's file are skipped. A call that raises after retries goes into `failed` and the run continues.
  - `load_judge(run, judge_version) -> list[LabelRecord]` (requires the file).

- [ ] **Step 1: Write failing tests:** `test_labels_every_passed_item`; `test_file_per_version` (judging v1 then v2 → two files, each with every item, versions correct); `test_resume_skips_existing` (FakeClient fails on item 2 → `failed == [id2]`; second call judges only item 2; no duplicate trace_ids in the file); `test_judge_temperature_below_generator` (the call's temperature equals `settings.judge_temperature` and is lower than `generator_temperature`); `test_judge_before_gate_names_missing_file`.
- [ ] **Step 2:** Run `uv run pytest tests/test_step4.py -q`; expect FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run `uv run pytest -q && uv run ruff check .`; expect PASS.
- [ ] **Step 5: Commit** `feat: step 4 judge, one file per judge version, resumable`.

### Task 6: Step 5, traces, segment metrics, exercises and charts

**Files:**
- Modify: `src/diyqa/step5_analyze.py`, `src/diyqa/exercises.py`, `tests/reference.py`
- Create: `src/diyqa/charts.py`, `tests/test_step5.py`, `tests/test_charts.py`

**Interfaces:**
- Consumes: `load_generated`, the gate file, `load_human`, `load_judge`, `TraceRecord`, `Settings.benchmark_counts/benchmark_source`.
- Produces:
  - Owner signatures (implemented in `tests/reference.py` only): `pass_rates(labels: list[LabelRecord]) -> dict[str, float]` (each of the 6 dimensions plus `"overall"`, as shares 0–1) and `agreement(human: list[LabelRecord], judge: list[LabelRecord]) -> dict[str, float]` (per dimension, share of trace_ids present in **both** lists where the two agree; raises `ValueError` if no trace_id is shared).
  - Exercise cases added to `exercises.py`: `PASS_RATE_CASES` (3 hand-made labels → exact expected shares, including `"overall"` counting only all-six passes; empty list → `ValueError`), `AGREEMENT_CASES` (judge has an extra item not in human → ignored; one disagreement on D2 out of 4 → `0.75`; no overlap → `ValueError`); `check_pass_rates(fn)`, `check_agreement(fn)`.
  - `build_traces(run, judge_version) -> list[TraceRecord]`: one per generated record, with gate result, human label (if any), judge label (if any) and per-dimension `agreement` where both exist; written to `RunPaths(run).traces`.
  - `analyze(run, judge_version, pass_rates, agreement) -> dict`: the metrics dict, written to `RunPaths(run).metrics`, with keys `run`, `judge_version`, `generator_versions`, `gate` (the report), `judge_by_segment` and `human_by_segment` (segment name → `pass_rates` output; segments `all`, `category:<value>`, `variant:<prompt_variant>`), `agreement` (`all`, `tune`, `holdout` → `agreement` output over the matching human labels), `targets_met` (per dimension: judge pass rate ≥ `settings.dim_targets[dim]`; `overall` ≥ 0.80; `agreement_holdout` per dimension ≥ 0.80). A wrong-shaped return from the owner's function raises `ValueError` naming the function.
  - `charts.py` (each saves a PNG under `VIZ_DIR` with the given file name prefix `run`, returns the path; titles and axis labels set; rates on a 0–1 axis): `dimension_pass_rates(metrics) -> Path`; `segment_heatmap(metrics) -> Path` (rows = category segments, columns = 6 dims, sequential colormap, values annotated); `agreement_chart(metrics_by_version: dict[str, dict]) -> Path` (agreement per dim on the holdout, one bar group per judge version, 0.80 line, diverging colormap); `distribution_chart(metrics, settings=SETTINGS) -> Path` (generated vs benchmark counts per category, side by side, subtitle `f"Benchmark: {settings.benchmark_source}"`); `before_after(baseline: dict, corrected: dict) -> Path` (paired bars per dim, judge pass rates).

- [ ] **Step 1: Add the reference `pass_rates` and `agreement`** to `tests/reference.py`.
- [ ] **Step 2: Write failing tests:** in `tests/test_exercises.py`, `test_reference_pass_rates_passes_all_cases`, `test_reference_agreement_passes_all_cases`, `test_agreement_without_overlap_case_present`. In `tests/test_step5.py` (fixture: a run built with Tasks 2–5 functions, a FakeClient and the references): `test_trace_joins_all_steps`; `test_agreement_split_tune_holdout` (holdout result uses only `split == "holdout"` labels); `test_segments_by_category_and_variant`; `test_targets_met_flags`; `test_analyze_before_judge_names_missing_file`; `test_owner_function_bad_shape_raises` (a `pass_rates` returning `{}` → `ValueError` mentioning `pass_rates`). In `tests/test_charts.py`: each chart function writes a non-empty PNG to a `tmp_path` `VIZ_DIR` (use the `Agg` backend).
- [ ] **Step 3:** Run `uv run pytest -q`; expect the new tests to fail.
- [ ] **Step 4:** Implement.
- [ ] **Step 5:** Run `uv run pytest -q && uv run ruff check .`; expect PASS.
- [ ] **Step 6: Commit** `feat: step 5 traces, segment metrics, pass-rate/agreement exercises, charts`.

### Task 7: Step 6 helpers

**Files:**
- Modify: `src/diyqa/step6_iterate.py`
- Create: `tests/test_step6.py`

**Interfaces:**
- Consumes: `generate`, `run_gate`, `judge`, `analyze`, `improvement` (exists).
- Produces:
  - `worst_agreement(metrics) -> list[tuple[str, float]]`: dimensions sorted by holdout agreement, lowest first.
  - `rank_segments(metrics) -> list[SegmentRank]` where `SegmentRank(segment: str, overall: float, worst_dim: str, worst_rate: float)`, category segments only, sorted by `overall` ascending (ties: by `worst_rate`).
  - `failure_rate(metrics) -> float` = `1 - judge_by_segment["all"]["overall"]`.
  - `compare(baseline_metrics, corrected_metrics) -> dict` with `baseline_failure`, `corrected_failure`, `improvement`, `meets_target` (≥ 0.80), and per-dimension before/after judge pass rates (plus human ones where both runs have labels).
  - `log_iteration(n: int, title: str, phase: str, change: str, hypothesis: str, result: str, decision: str, next_step: str, min_agreement: float | None, failure_rate: float | None, path: Path = ITERATION_LOG) -> None`: appends the brief's `### Iteration N` block **and** a row to the summary table at the top of the file (the table's header already exists); dates as `YYYY-MM-DD` (today).
  - `rerun_auto(run, prompt_version, judge_version, n, precheck, normalize_question, gen_client, gen_model, judge_client, judge_model, settings=SETTINGS) -> GateReport`: `generate` → `run_gate` → `judge` on a new run (refuses with `ValueError` if `RunPaths(run).dir` already has a generated file). Labeling stays a separate, interactive step.

- [ ] **Step 1: Write failing tests:** `test_worst_agreement_order`; `test_rank_segments_lowest_first`; `test_compare_improvement` (baseline overall 0.68, corrected 0.95 → failures 0.32 and 0.05, improvement ≈ 0.84375, `meets_target`); `test_log_iteration_appends_block_and_row` (on a copy of `iteration-log.md` in `tmp_path`: one new table row, one `### Iteration 3:` heading, the `**Hypothesis**` line present); `test_rerun_refuses_existing_run`.
- [ ] **Step 2:** Run `uv run pytest tests/test_step6.py -q`; expect FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run `uv run pytest -q && uv run ruff check .`; expect PASS.
- [ ] **Step 5: Commit** `feat: step 6 ranking, comparison, iteration log and rerun helpers`.

### Task 8: The notebook

**Files:**
- Create: `pipeline.ipynb`, `tests/test_notebook.py`
- Modify: `README.md` (a "Working in the notebook" section)

**Interfaces:**
- Consumes: everything above.

Notebook sections, in order (markdown cell explaining the step and what to look at, then code cells):

| Section | Code cells |
|---|---|
| 0 Setup | `RUN = "baseline"`, `GEN_PROMPT = "v1-baseline"`, `JUDGE = "v1"`; key present check (prints "key found" or how to set it, never the value); settings shown; clients from `llm.generator_client()` / `judge_client()` |
| 1 Generate | ✍ a markdown cell pointing to `prompts/generator/v1-baseline.yaml` and the ≥ 15% baseline failure goal; `generate(RUN, GEN_PROMPT, SETTINGS.items_per_run, ...)`; a pandas view of 5 items and the error count |
| 2 Gate | ✍ empty `def precheck(item): ...` and `def normalize_question(q): ...` with docstrings from `exercises.py`; ✔ `check_precheck(precheck)`, `check_normalize(normalize_question)`; `run_gate(...)`; report shown; a `top_up(...)` cell (commented out) for a short category |
| 3 Label | `label(RUN)`; progress line |
| 4 Judge | ✍ markdown pointing to `prompts/judge/v1.yaml`; `judge(RUN, JUDGE, ...)`; summary |
| 5 Analyze | ✍ empty `def pass_rates(labels): ...` and `def agreement(human, judge): ...`; ✔ check cells; `analyze(...)`; tables; the four run charts displayed inline |
| 6A Calibrate | `worst_agreement(metrics)`; the disagreeing items on the worst dimension (from traces, tune split only); how to add `prompts/judge/v2.yaml` and rerun sections 4–5 with `JUDGE = "v2"`; agreement chart across versions; `log_iteration(...)` template cell |
| 6B Fix generator | `rank_segments(metrics)`; how to add a generator version; `rerun_auto(...)` with a new run name; reminder to label it (section 3 with the new run) and analyze it; `compare(...)`; before/after chart; `log_iteration(...)` template cell |
| 7 Graduate | how to move a working owner function into `src/diyqa/` (`owner.py`) and replace the cell with an import |

- [ ] **Step 1: Write failing test** `tests/test_notebook.py`: `test_notebook_cells_parse` (load the `.ipynb` as JSON, `ast.parse` every code cell after stripping lines starting with `%` or `!`); `test_owner_functions_left_empty` (the cells defining `precheck`, `normalize_question`, `pass_rates`, `agreement` have bodies of only a docstring and `...` or `raise NotImplementedError`); `test_no_reference_import` (no cell mentions `reference`).
- [ ] **Step 2:** Run `uv run pytest tests/test_notebook.py -q`; expect FAIL (no notebook).
- [ ] **Step 3:** Write `pipeline.ipynb` (nbformat 4, kernel `python3`), with the cells above, and the README section: open in VS Code, select the `.venv` kernel, export the API key in the shell before launching VS Code (`code .`).
- [ ] **Step 4:** Run `uv run pytest -q && uv run ruff check .`; expect PASS.
- [ ] **Step 5: Commit** `feat: pipeline notebook with exercises and check cells`.
