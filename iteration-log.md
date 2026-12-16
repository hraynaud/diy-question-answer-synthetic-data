# Iteration log

| Iteration | Phase | Change | Min human/LLM agreement | Overall failure rate | Decision |
|---|---|---|---|---|---|
| 0 | A | Baseline: judge `v1` on `gen-v1.1-baseline` | 50% (D1, tune) | 75% judge / 43% human | Baseline |
| 1 | A | Judge `v2`: D1 no longer asks for safety or tips | 55% (D1, tune) | 83% judge | Keep |
| 2 | A | Judge `v3`: reason for each failed dimension | 73% (D1, tune) | 82% judge | Keep |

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
- **Result**: Hypothesis refuted. D1 stayed fail on all 5 predicted items (001, 006, 007, 015,
  047), including 007 and 015 where the judge's D6 flipped to pass.

  | Agreement | D1 completeness | D2 safety | D3 tools | D4 scope | D5 clarity | D6 tips |
  |---|---|---|---|---|---|---|
  | tune, v1 → v2 | 50% → 55% | 91% → 91% | 100% → 100% | 100% → 100% | 100% → 100% | 59% → 64% |
  | holdout, v1 → v2 | 50% → 50% | 75% → 62% | 100% → 100% | 100% → 100% | 88% → 100% | 38% → 38% |

  Judge overall pass rate 25% → 17% (failure 75% → 83%). The only tune D1 item that flipped
  is 027, which was in the "jargon rule too broad" group, not the predicted group.

  **Noise check (judge `v1-rerun`, same system and user text as v1, run again).** The judge
  model rejects a temperature setting (`src/diyqa/config.py:21`), so each run samples afresh.
  Items whose judge score flipped:

  | Dimension | v1 vs v1-rerun (no change) | v1 vs v2 (D1 changed) |
  |---|---|---|
  | D1 completeness | 6 of 60 | 5 of 60 |
  | D2 safety | 5 of 60 | 12 of 60 |
  | D3 tools | 0 | 0 |
  | D4 scope | 0 | 0 |
  | D5 clarity | 1 | 1 |
  | D6 tips | 7 of 60 | 12 of 60 |

  - v2's effect on D1 (5 flips) is within run-to-run noise (6): no measurable effect.
  - D2 and D6 moved more under v2 (12 each) than between identical runs (5 and 7), though
    their text didn't change. Either the D1 edit shifted how the judge reads the whole item,
    or two runs are too few to pin the noise down. Not settled.
  - Agreement with my labels is stable across identical runs: tune D1 11/22 both times, D6
    13/22 vs 14/22. The flips mostly cancel out or fall on unlabelled items. So the judge's
    disagreements with me are systematic, not noise.
  - Rule of thumb for later iterations: on tune (22 items) a change of 1 item (~5 points) is
    noise; look for at least 3 items (~14 points) before crediting a prompt change.
- **Decision**: Keep v2. No measurable effect on D1, but no harm either, and a D1 that doesn't
  also score safety and tips keeps the dimensions separate as the rubric intends.
- **Next step**: Iteration 2: the judge reports a reason for each failed dimension.

### Label correction: D1 under D-014 (not a prompt change)
- **Date**: 2026-12-15
- **Change**: Re-checked D1 on all 30 labelled items with `review_dim`, applying D-014 (a part
  whose name rarely comes up in everyday language needs a description). 9 labels changed; no
  other dimension and no split changed. `runs/` isn't in git, so this list is the record:
  - pass → fail: 001, 006, 007, 012, 027, 047, 050 (tune); 022 (holdout, "shower valve
    cartridge" in step 6)
  - fail → pass: 043 (tune)
- **Why**: my D1 labels were more lenient than D-012 as written (`docs/decisions.md`, D-014).
- **Result**: agreement with my corrected labels, no new judge calls:

  | Judge run | D1 tune | D1 holdout | D6 tune | D6 holdout |
  |---|---|---|---|---|
  | v1 | 50% → 77% | 50% → 62% | 59% | 38% |
  | v1-rerun | 86% | 62% | 64% | 50% |
  | v2 | 55% → 73% | 50% → 62% | 64% | 38% |

  Human baseline: D1 pass 77% → 53%, overall pass 57% → 40% (failure 43% → 60%).
- **Reading**: tune D1 is now near the 80% target, but the two identical v1 runs differ by 2
  items (77% vs 86%), so it isn't met yet. D6 is now the worst dimension: the judge fails tips
  on 8-9 tune items I pass, and I pass D6 on all 30.
- **Next step**: decide Iteration 1 (keep v2 or not); then Iteration 2, the judge reports a
  reason for each failed dimension, aimed first at D6.

### Iteration 2: Judge reports a reason for each failed dimension
- **Date**: 2026-12-15
- **Change**: `prompts/judge/v3.yaml` = v2 plus `ask_reasons: true` and one system line asking
  for a one-sentence reason, quoting the item, for each dimension scored 0. Rubric text
  unchanged. The reasons are saved on each judge label (`reasons`) and in the traces.
- **Hypothesis**: This is a diagnostic change, not a fix. Agreement should stay within noise
  of v2 (tune: within 1-2 items per dimension). The reasons should show why the judge fails
  D6 on tips I pass (8-9 tune items) and D1 on the 3 holdout items with no D-014 part (009,
  028, 058). Asking for reasons could itself shift scores; if agreement moves by 3+ items on
  a dimension, note that before reading anything into it.
- **Result**: Hypothesis refuted for D6 and D2: asking for reasons changed the scores, not
  just explained them. Agreement with my labels (D1 labels corrected under D-014):

  | Agreement | D1 | D2 | D3 | D4 | D5 | D6 |
  |---|---|---|---|---|---|---|
  | tune, v2 → v3 | 73% → 73% | 91% → 77% | 100% | 100% | 100% | 64% → **95%** |
  | holdout, v2 → v3 | 62% → 75% | 62% → 62% | 100% | 100% | 100% | 38% → 62% |

  Judge overall pass 17% → 18%. 49 of 60 labels carry reasons (11 pass every dimension).
  - **D6** moved 7 tune items toward my labels, far beyond noise (1-2). Having to quote what
    fails seems to stop the judge failing tips by default. Remaining D6 disagreements: 053
    (tune), 009, 031, 037 (holdout); the judge says those tips restate steps or are generic.
  - **D2** moved 3 tune items away from my labels. Every D2 reason applies D-013 literally: a
    precaution with no named hazard ("shut off the breaker and verify with a voltage tester",
    no mention of shock). Disputed: 006, 019, 043, 055 (tune), 028, 037, 058 (holdout); my
    labels pass them, D-013 as written would fail them. 012: judge passes, I fail.
  - **D1** reasons fall in two groups. Technical terms not on D-014's lists: 009
    "disconnect", 028 "canopy and downrod set screws", 060 "joists". Missing or contradictory
    steps: 008 (no ground wire), 015 (screw sizes contradict; shim direction), 043 (no
    continuity check guidance), 051 (hinge adjustment and gasket too thin). 001: judge
    passes, I fail.
- **Decision**: Keep v3. The D6 gain (+7 tune items) is far beyond the 1-2 item noise, and
  the reasons make every remaining disagreement readable.
- **Next step**: label correction for D2 under D-013 (re-check all 30 items), then decide the
  new D-014 parts (disconnect, canopy/downrod set screws, joists).
