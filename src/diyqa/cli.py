"""`uv run diyqa <step> ...`: each step runs on its own and reads the previous step's files."""

from __future__ import annotations

import argparse

from diyqa import (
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

    g = sub.add_parser("generate", help="Step 1")
    g.add_argument("--run", required=True)
    g.add_argument("--prompt", default="v1-baseline", help="generator prompt version")
    g.add_argument("-n", type=int)

    q = sub.add_parser("gate", help="Step 2")
    q.add_argument("--run", required=True)

    lab = sub.add_parser("label", help="Step 3 (human)")
    lab.add_argument("--run", required=True)
    lab.add_argument("--limit", type=int, default=20)

    j = sub.add_parser("judge", help="Step 4")
    j.add_argument("--run", required=True)
    j.add_argument("--judge", default="v1", help="judge prompt version")

    a = sub.add_parser("analyze", help="Step 5")
    a.add_argument("--run", required=True)
    a.add_argument("--judge", default="v1")
    a.add_argument("--compare-to", help="baseline run for before/after charts")

    i = sub.add_parser("iterate", help="Step 6")
    i.add_argument("phase", choices=["a", "b"])
    i.add_argument("--run", required=True)
    i.add_argument("--judge", default="v1")

    args = p.parse_args(argv)
    match args.cmd:
        case "generate":
            step1_generate.run(args.run, args.prompt, args.n)
        case "gate":
            step2_gate.run(args.run)
        case "label":
            step3_label.run(args.run, args.limit)
        case "judge":
            step4_judge.run(args.run, args.judge)
        case "analyze":
            step5_analyze.run(args.run, args.judge, args.compare_to)
        case "iterate":
            (step6_iterate.phase_a if args.phase == "a" else step6_iterate.phase_b)(
                args.run, args.judge
            )
