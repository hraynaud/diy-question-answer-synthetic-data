"""`uv run diyqa <step> ...`: each step runs on its own and reads the previous step's files."""

from __future__ import annotations

import argparse

from diyqa import (
    config,
    step1_generate,
    step2_gate,
    step3_label,
    step4_judge,
    step5_analyze,
    step6_iterate,
)


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="diyqa")
    sub = p.add_subparsers(dest="cmd", required=True)

    step1_generator(sub)

    step2_structure_gate(sub)

    step3_human_labeler(sub)

    step4_llm_judge(sub)

    step4_analyzer(sub)

    step6_iterator(sub)

    args = p.parse_args(argv)

    match args.cmd:
        case "generate":
            step1_generate.run(args.run, args.prompt, args.num_items_to_generate)
        case "gate":
            step2_gate.run(args.run)
        case "label":
            step3_label.run(args.run, args.target, args.split)
        case "judge":
            step4_judge.run(args.run, args.judge)
        case "analyze":
            metrics = step5_analyze.run(args.run, args.judge)
            if args.compare_to:
                step6_iterate.report_comparison(args.compare_to, metrics)
        case "iterate":
            (step6_iterate.phase_a if args.phase == "a" else step6_iterate.phase_b)(
                args.run, args.judge
            )


def step1_generator(sub):
    generator = sub.add_parser("generate", help="Step 1")
    generator.add_argument("--run", required=True)
    generator.add_argument("--prompt", default="v1-baseline", help="generator prompt version")
    generator.add_argument("-n", "--num-items-to-generate", type=int, dest="num_items_to_generate")


def step2_structure_gate(sub):
    gate = sub.add_parser("gate", help="Step 2")
    gate.add_argument("--run", required=True)


def step3_human_labeler(sub):
    label = sub.add_parser("label", help="Step 3 (human)")
    label.add_argument("--run", required=True)
    label.add_argument(
        "--target", type=int, help="total human labels to reach (default: settings, 30)"
    )
    label.add_argument(
        "--split",
        choices=["tune", "holdout"],
        help="put every new label in this split (default: hashed from the trace id)",
    )


def step4_llm_judge(sub):
    judge = sub.add_parser("judge", help="Step 4")
    judge.add_argument("--run", required=True)
    judge.add_argument("--judge", default=config.TRUSTED_JUDGE, help="judge prompt version")


def step4_analyzer(sub):
    analyze = sub.add_parser("analyze", help="Step 5")
    analyze.add_argument("--run", required=True)
    analyze.add_argument("--judge", default=config.TRUSTED_JUDGE)
    analyze.add_argument("--compare-to", help="baseline run for before/after charts")


def step6_iterator(sub):
    iterate = sub.add_parser("iterate", help="Step 6")
    iterate.add_argument("phase", choices=["a", "b"])
    iterate.add_argument("--run", required=True)
    iterate.add_argument("--judge", default=config.TRUSTED_JUDGE)
