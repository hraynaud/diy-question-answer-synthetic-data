# DIY repair Q&A: synthetic data with a calibrated judge

The brief is `project-description.md` (converted from `project-description.rtf`).

## Setup

```bash
uv sync
export ANTHROPIC_API_KEY=...   # or another provider; models are set in src/diyqa/config.py
uv run pytest
```

## Working in the notebook

`pipeline.ipynb` walks through the six steps in order. Cells marked ✍ are yours to write, and
cells marked ✔ check your function on worked examples. Everything else calls the tested
`diyqa` package.

1. In a terminal: `export ANTHROPIC_API_KEY=...`, then `uv sync` and `code .` (VS Code inherits
   the key from that terminal).
2. Open `pipeline.ipynb` and pick the `.venv` interpreter as the kernel when VS Code asks.
3. Run Section 0, then work down. After a kernel restart, run Section 0 again and continue from
   any section: each one reads the files the previous step wrote under `runs/<run>/`.

`tests/reference.py` holds working versions of your four functions for testing the plumbing.
Don't open it if you want to solve the exercises yourself.

## Run the pipeline (CLI, not wired yet)

Each step reads the files the previous step wrote under `runs/<run>/`.

| Step | Command | Writes |
|---|---|---|
| 1 Generate | `uv run diyqa generate --run baseline --prompt v1-baseline` | `step1_generated.jsonl` |
| 2 Gate | `uv run diyqa gate --run baseline` | `step2_gate.jsonl`, `step2_report.json` |
| 3 Human labels | `uv run diyqa label --run baseline --limit 20` | `step3_human_labels.jsonl` |
| 4 LLM judge | `uv run diyqa judge --run baseline --judge v1` | `step4_judge_labels.jsonl` |
| 5 Analyze | `uv run diyqa analyze --run baseline --judge v1` | `step5_metrics.v1.json`, `traces.v1.jsonl`, `visualizations/*.png` (one set per judge version) |
| 6A Calibrate judge | `uv run diyqa iterate a --run baseline --judge v1` | entry in `iteration-log.md` |
| 6B Fix generator | `uv run diyqa iterate b --run baseline --judge v2` | entry in `iteration-log.md` |

After Phase B, write a new generator prompt (for example `prompts/generator/v2-…yaml`) and run
steps 1–5 again under a new run name, with `--compare-to baseline` on `analyze`.

## Layout

| Path | Holds |
|---|---|
| `src/diyqa/schemas.py` | Pydantic models: Q&A item, gate result, label record, trace record |
| `src/diyqa/step*.py` | One module per step |
| `prompts/{generator,judge}/` | Versioned prompt templates; a new file per change |
| `runs/<run>/` | Outputs of each run (baseline and corrected kept apart) |
| `visualizations/` | Chart PNGs |
| `iteration-log.md` | Every prompt change, with its hypothesis, result and decision |

## Status

The plumbing for all six steps is implemented and tested, and the notebook drives it. The CLI commands are still stubs: they get wired up once your functions have moved into the package (notebook Section 7).
