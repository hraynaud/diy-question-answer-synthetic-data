"""Step 4: LLM-as-Judge.

A different prompt and model than the generator, more effort, with structured output
(DimScores). Labels go to one file per judge prompt version, so Phase A can rerun the
judge on the same items without overwriting. Resumable: items already judged with this
version are skipped; a call that fails is reported and can be retried by running again.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from diyqa import jsonl, prompts
from diyqa.config import SETTINGS, RunPaths, Settings
from diyqa.llm import LLMClient, ask_llm_for, client_for
from diyqa.schemas import DimScores, JudgeVerdict, LabelRecord
from diyqa.step2_gate import passed_items


@dataclass(frozen=True)
class JudgeSummary:
    run: str
    judge_version: str
    judged: int
    skipped_existing: int
    failed: list[str] = field(default_factory=list)
    reasks: int = 0  # answers Instructor rejected and re-asked, across the judged items


def load_judge(run: str, judge_version: str) -> list[LabelRecord]:
    paths = RunPaths(run)
    return list(jsonl.read(paths.require(paths.judge(judge_version)), LabelRecord))


def judge(
    run: str,
    judge_version: str,
    client: LLMClient,
    model: str,
    settings: Settings = SETTINGS,
) -> JudgeSummary:
    items = passed_items(run)
    template = prompts.load("judge", judge_version)
    path = RunPaths(run).judge(judge_version)
    done = {r.trace_id for r in jsonl.read(path, LabelRecord)}
    judged, reasks, failed = 0, 0, []
    for rec in items:
        if rec.trace_id in done:
            continue
        user = template.render_user(item_json=rec.item.model_dump_json(indent=2))
        response_model = JudgeVerdict if template.ask_reasons else DimScores
        try:
            reply = ask_llm_for(
                client, response_model, template.system, user, settings.judge_effort, settings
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
                reasons=_reasons(reply.parsed),
                **reply.parsed.as_dict(),
            ),
        )
        judged += 1
        reasks += reply.reasks
    summary = JudgeSummary(run, judge_version, judged, len(done), failed, reasks)
    print(
        f"{run} · judge {judge_version} ({model}): {judged} judged, "
        f"{len(done)} already done, {len(failed)} failed, {reasks} re-asks"
    )
    return summary


def _reasons(parsed: DimScores) -> dict[str, str] | None:
    if isinstance(parsed, JudgeVerdict):
        return parsed.reasons_by_dimension()
    return None


def judge_model_for(judge_version: str, settings: Settings = SETTINGS) -> str:
    """The model a judge prompt runs on: its own `model` if it names one, else the setting."""
    return prompts.load("judge", judge_version).model or settings.judge_model


def run(run_name: str, judge_version: str) -> None:
    model = judge_model_for(judge_version)
    judge(run_name, judge_version, client_for(model), model)
