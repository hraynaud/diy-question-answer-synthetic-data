"""Step 4: LLM-as-Judge.

A different prompt and a lower temperature than the generator, with structured output
(DimScores). Labels go to one file per judge prompt version, so Phase A can rerun the
judge on the same items without overwriting. Resumable: items already judged with this
version are skipped; a call that fails is reported and can be retried by running again.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from diyqa import jsonl, prompts
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.llm import StructuredClient, call_structured
from diyqa.schemas import DimScores, LabelRecord
from diyqa.step2_gate import passed_items


@dataclass(frozen=True)
class JudgeSummary:
    run: str
    judge_version: str
    judged: int
    skipped_existing: int
    failed: list[str] = field(default_factory=list)


def load_judge(run: str, judge_version: str) -> list[LabelRecord]:
    paths = RunPaths(run)
    return list(jsonl.read(paths.require(paths.judge(judge_version)), LabelRecord))


def judge(
    run: str,
    judge_version: str,
    client: StructuredClient,
    model: str,
    settings: Settings = SETTINGS,
) -> JudgeSummary:
    items = passed_items(run)
    template = prompts.load("judge", judge_version)
    path = RunPaths(run).judge(judge_version)
    done = {r.trace_id for r in jsonl.read(path, LabelRecord)}
    judged, failed = 0, []
    for rec in items:
        if rec.trace_id in done:
            continue
        user = template.render_user(item_json=rec.item.model_dump_json(indent=2))
        try:
            scores, _ = call_structured(
                client, DimScores, template.system, user, settings.judge_temperature, settings
            )
        except Exception as e:  # noqa: BLE001 - report and continue; rerun to retry
            print(f"{rec.trace_id}: judge call failed: {type(e).__name__}: {e}")
            failed.append(rec.trace_id)
            continue
        jsonl.append(
            path,
            LabelRecord(
                trace_id=rec.trace_id,
                labeler="llm_judge",
                judge_prompt_version=judge_version,
                **scores.as_dict(),
            ),
        )
        judged += 1
    summary = JudgeSummary(run, judge_version, judged, len(done), failed)
    print(
        f"{run} · judge {judge_version} ({model}): {judged} judged, "
        f"{len(done)} already done, {len(failed)} failed"
    )
    return summary


def run(run: str, judge_version: str) -> None:
    raise NotImplementedError("CLI wiring comes after the notebook")
