# Iteration log

| Iteration | Phase | Change | Min human/LLM agreement | Overall failure rate | Decision |
|---|---|---|---|---|---|
| 0 | A | Baseline: judge `v1` on `gen-v1.1-baseline` | 50% (D1, tune) | 75% judge / 43% human | Baseline |
| 1 | A | Judge `v2`: D1 no longer asks for safety or tips | pending | pending | pending |

<!-- One entry per prompt change (generator or judge):

### Iteration N: [Brief title]
- **Date**: YYYY-MM-DD
- **Change**:
- **Hypothesis**:
- **Result**:
- **Decision**: Keep / revert / modify further
- **Next step**:
-->

### Iteration 0: Judge v1 baseline
- **Date**: 2026-12-13
- **Change**: None. Judge `prompts/judge/v1.yaml` on run `gen-v1.1-baseline` (60 items judged,
  30 hand-labelled: 22 tune, 8 holdout)
- **Hypothesis**: n/a (starting point)
- **Result**: Agreement with my labels per dimension:

  | Split | D1 completeness | D2 safety | D3 tools | D4 scope | D5 clarity | D6 tips |
  |---|---|---|---|---|---|---|
  | tune (22) | **50%** | 91% | 100% | 100% | 100% | **59%** |
  | holdout (8) | **50%** | **75%** | 100% | 100% | 88% | **38%** |

  Judge overall pass rate 25% (75% fail) vs 57% on my labels (43% fail).

  **Judge failed, I passed** (22 items; ❌ = disagreement):

  | Item | Split | D1 completeness | D2 safety | D3 tools | D4 scope | D5 clarity | D6 tips |
  |---|---|---|---|---|---|---|---|
  | 001 | tune | ❌ |  |  |  |  | ❌ |
  | 006 | tune | ❌ |  |  |  |  | ❌ |
  | 007 | tune | ❌ |  |  |  |  | ❌ |
  | 008 | tune | ❌ |  |  |  |  |  |
  | 012 | tune | ❌ |  |  |  |  |  |
  | 015 | tune | ❌ | ❌ |  |  |  | ❌ |
  | 019 | tune |  | ❌ |  |  |  | ❌ |
  | 027 | tune | ❌ |  |  |  |  |  |
  | 043 | tune |  |  |  |  |  | ❌ |
  | 047 | tune | ❌ |  |  |  |  | ❌ |
  | 050 | tune | ❌ |  |  |  |  |  |
  | 051 | tune | ❌ |  |  |  |  |  |
  | 053 | tune |  |  |  |  |  | ❌ |
  | 057 | tune |  |  |  |  |  | ❌ |
  | 009 | holdout | ❌ |  |  |  | ❌ | ❌ |
  | 013 | holdout |  |  |  |  |  | ❌ |
  | 017 | holdout |  |  |  |  |  | ❌ |
  | 022 | holdout | ❌ |  |  |  |  |  |
  | 028 | holdout | ❌ |  |  |  |  |  |
  | 031 | holdout |  |  |  |  |  | ❌ |
  | 037 | holdout |  | ❌ |  |  |  | ❌ |
  | 058 | holdout | ❌ |  |  |  |  |  |
  | **Total** | | **14** | **3** | 0 | 0 | **1** | **14** |

  **Judge passed, I failed** (2 items):

  | Item | Split | D1 completeness | D2 safety | D3 tools | D4 scope | D5 clarity | D6 tips |
  |---|---|---|---|---|---|---|---|
  | 057 | tune | ❌ |  |  |  |  |  |
  | 009 | holdout |  | ❌ |  |  |  |  |
  | **Total** | | **1** | **1** | 0 | 0 | 0 | 0 |

  The judge is too strict: 28 of its 30 disagreements with me are fails where I passed,
  concentrated in D1 and D6, often on the same items (001, 006, 007, 015, 047, 009).
- **Decision**: Baseline. D1, D2 (holdout) and D6 are below the 80% target.
- **Next step**: Read the tune disagreements on D1 and D6 and note why the judge failed
  each one, then make one rubric change in `v2.yaml`, starting with D1.

### Iteration 1: Decouple D1 from D2 and D6
- **Date**: 2026-12-13
- **Change**: `prompts/judge/v2.yaml`. The D1 rubric no longer lists "safety, a useful tip" as
  part of a complete answer, and says D1 is scored on the answer, tools and steps only, since
  D2 and D6 score safety and tips. Nothing else changed (`diff prompts/judge/v1.yaml
  prompts/judge/v2.yaml`).
- **Hypothesis**: The judge folds its D2 and D6 verdicts into D1. Evidence: 5 of the 10 tune
  items where the judge fails D1 and I pass it also fail D6 on the judge (001, 006, 007, 015,
  047); 015 also fails D2. Notes: `docs/runs/judge-v1-d1-disagreements.md`.
  - **Prediction**: D1 flips to pass on those 5 items, and the judge's D6 scores on them stay
    the same. Tune D1 agreement rises from 50% (11 of 22) to at most 73% (16 of 22). Not
    enough for 80% on its own: the other 5 D1 disagreements (008, 012, 027, 050, 051) pass D2
    and D6, so this change can't explain them.
  - **Refuted if**: D1 still fails on those 5 items. Then the overlap was coincidence.
- **Result**: pending (run `judge --judge v2`, then `analyze`)
- **Decision**: pending
- **Next step**: pending
