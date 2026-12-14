# Iteration log

| Iteration | Phase | Change | Min human/LLM agreement | Overall failure rate | Decision |
|---|---|---|---|---|---|
| 0 | A | Baseline: judge `v1` on `gen-v1.1-baseline` | 50% (D1, tune) | 75% judge / 43% human | Baseline |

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
