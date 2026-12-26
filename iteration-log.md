# Iteration log

| Iteration | Phase | Change | Min human/LLM agreement | Overall failure rate | Decision |
|---|---|---|---|---|---|
| 0 | A | Baseline: judge `v1` on `gen-v1.1-baseline` | 50% (D1, tune) | 75% judge / 43% human | Baseline |
| 1 | A | Judge `v2`: D1 no longer asks for safety or tips | 55% (D1, tune) | 83% judge | Keep |
| 2 | A | Judge `v3`: reason for each failed dimension | 73% (D1, tune) | 82% judge | Keep |
| 3 | A | Judge `v4`: D1/D2 rubric carry D-013, D-014, D-015 | 91% (D6 tune); holdout D6 75% | 87% judge / 80% human | Keep |
| 4 | A | Judge `v5`: D6 rubric carries D-016 | 27% (D6, tune) | 100% judge / 80% human | Revert |
| 5 | A | Judge `v6`: D6 carries revised D-016; D1 holds fix-tips to step standard | 64% (D6, tune) | 87% judge / 83% human | Revert |
| 6 | A | Judge `v7`: v6 + tools/safety overlap is not a repeat (D6) | 77% (D6, tune; rerun 77%) | 88% judge / 83% human | Keep |
| 7 | A | Judge `v8`: D2 carries the 2026-12-18 D-013 limits | 96% (D2, tune) | 92% judge / 87% human | Keep |
| 8 | A | Judge `v9`: literal D6 tip test (D-016) | 73% (D6, tune) / 67% (holdout) | 88% judge / 92% human | Superseded by v10 |
| 9 | A | Judge `v10`: D6 "new" and "complete" made strict (D-016 amendment) | 84% (D6, tune) / 73% (holdout); 98% / 93% after label correction | 95% judge / 93% human | Keep: v10 is the trusted judge |
| B1 | B | Generator `v2-safety-harm`: precautions name their harm (D-013) | - | 90% judge (baseline 95%); v11: 88% (baseline 92%) | Keep; hand-check found a D4 fail the judge passed (D-018) |
| 10 | A | Judge `v11`: D-018 in D4, steps vs safety contradiction in D1 | 82% (D6, tune: noise, text unchanged); D1 96% / 87%, D4 100% / 87% | 92% judge / 93% human | Keep: v11 is the trusted judge |
| B2 | B | Generator `v3-terms-tools`: D1 completeness (D-014, D-015, D-018) | - | 73% judge (B1 88%) | Keep; D3–D5 hand-check 10/10 pass; safety text exaggerated |
| B3 | B | Generator `v4-tips`: tips pass D-016's literal test | - | 53% judge (B2 73%) | Keep; D3–D5 hand-check 10/10 pass |
| B4 | B | Generator `v5-step-order`: steps walked through for state and order (D1) | - | 42% judge (B3 53%) | Keep; D3–D5 hand-check 10/10 pass; D1: judge misses 008, 009 adds a D-015 rule |
| B5 | B | Generator `v6-fix-steps`: every fix, check and part gets steps or a hand-off, check after each fix (D1); tips written last, no repeats (D6) | - | 25% judge (B4 42%) | Keep; D3–D5 hand-check 10/10 pass; check-after-fix fails 2 of 10 |
| B6 | B | Generator `v7-branches`: no step numbers in branches, check and stop after each fix, stops credit only the fix made (D1) | - | 27% judge (B5 25%) | Keep (cross-references fixed); D3–D5 hand-check 10/10 pass |
| B7 | B | Generator `v8-category-notes`: integral steps for plumbing and general, other categories unchanged as control (D1) | - | 14% judge (B6 27%; baseline 92%, 85% reduction) | Keep: meets the <= 18% target; D3–D5 hand-check 10/10 pass |
| B8 | B | Generator model Haiku 5.5 -> Opus 5.5, with v1.1 baseline on Opus for a 2x2 | - | - | Not run: B7 met the target |
| Final | B | Fresh run of `v8-category-notes` (`gen-v8-final`), >= 20 blind hand labels before judging | 65% (D1, holdout, blind) | 29% judge (B7 14%) / 25% human (20 items) | Misses: judge model test next |
| J1 | A | Judge `v11-opus`: v11's text unchanged, run on Opus 5.5 instead of Sonnet 5.5 | 55% (D1, final holdout; v11 65%); baseline D2 holdout 80% (v11 93%) | 46% judge on final (v11 29%); 95% on baseline (v11 92%) | Refuted: judge stays v11 on Sonnet |
| B9 | B | Generator `v9-concise`: v8 plus a final length pass (say each thing once, steps <= ~40 words, item ~600 words) | 100% (D1, holdout, 10 items) | 22% judge (v8 pooled 21%) / 20% human (10 items); median 573 words (v8 924) | Keep: same quality, 38% shorter |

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

### Label correction: D2 under D-013 (not a prompt change)
- **Date**: 2026-12-15
- **Change**: Re-checked D2 on all 30 labelled items with `review_dim`, applying D-013 and its
  two clarifications of today (a few words naming the hazard are enough; one stated hazard with
  its precaution is enough). 8 labels changed, all pass → fail; no other dimension and no split
  changed. `runs/` isn't in git, so this list is the record:
  - pass → fail: 006, 019, 027, 043, 047, 050, 055 (tune); 028 (holdout)
- **D-013 clarified again** from this re-check: damage to the part being worked on from poor
  technique is a tip, not a safety hazard (012, 027, 047), and "avoid drilling into wiring" must
  name the consequence (shock, burst pipe) to count (050).
- **Result**: agreement with my corrected labels, no new judge calls:

  | Judge run | D2 tune | D2 holdout |
  |---|---|---|
  | v1 | 15/22 (68%) | 5/8 (62%) |
  | v1-rerun | 15/22 (68%) | 5/8 (62%) |
  | v2 | 17/22 (77%) | 6/8 (75%) |
  | v3 | 17/22 (77%) → 18/22 (82%) | 5/8 (62%) → 6/8 (75%) |

  Human baseline: overall pass 12/30 → 9/30 (failure 60% → 70%).
- **Reading**: the judge now agrees on 006, 019, 043, 055 and 028. It disagrees in both
  directions:
  - judge passes, I fail: 012, 027, 047 (crack-the-part advice, now a tip under D-013) and 050
    (consequence of hitting wiring not named). The v3 prompt doesn't carry today's D-013
    clarifications, so this is expected.
  - judge fails, I pass: 058 (judge calls "avoid working under it without support" too vague,
    though the fall hazard is stated) and 037 (gas leak implied by "if you smell gas").
- **Next step**: the next judge prompt carries D-013's clarifications into the D2 rubric. First,
  the D1 items: decide the new D-014 parts (disconnect, canopy/downrod set screws, joists) and
  read the completeness reasons for 008, 015, 043, 051, so one prompt change covers D1 and D2.

### Label correction: D1 for parts added to D-014 (not a prompt change)
- **Date**: 2026-12-15
- **Change**: D-014 gained joists and downrod (obvious), canopy and set screws (need a
  description), and the AC disconnect (needs where it is relative to the unit and what it looks
  like). Re-checked the 3 labelled items that use them: 028 (holdout, "canopy and downrod set
  screws"), 029 (tune, "the outdoor condenser's disconnect") and 009 (holdout, "turn off power at
  the disconnect"). All three pass → fail.
- **Result**: D1 agreement, no new judge calls:

  | Judge run | D1 tune | D1 holdout |
  |---|---|---|
  | v1 | 17/22 → 16/22 | 5/8 → 7/8 |
  | v1-rerun | 19/22 → 18/22 | 5/8 → 7/8 |
  | v2 | 16/22 → 15/22 | 5/8 → 7/8 |
  | v3 | 16/22 → 15/22 (68%) | 6/8 → 8/8 |

  Human baseline: overall pass 9/30 → 8/30.
- **Reading**: holdout D1 now agrees fully; tune lost 029, which the judge passes. The 7 tune
  disagreements left on v3: judge fails, I pass 008, 015, 043, 051 (completeness) and 060
  ("joists", now obvious under D-014); judge passes, I fail 001 and 029.
- **Next step**: judge v4 carries D-014 (test and lists) into D1 and D-013's clarifications into
  D2; read the completeness reasons for 008, 015, 043, 051 first.

### Label correction: D1 under D-015 (not a prompt change)
- **Date**: 2026-12-16
- **Change**: D-015 sets what "complete" means for D1: the steps work in order, every named
  cause has a fix (a professional referral counts), nothing integral is missing (simple,
  unavoidable steps and housekeeping are obvious), and the whole item counts, tips included.
  Re-checked D1 on all 30 labelled items. 1 label changed: 015 (tune) pass → fail (tools list
  says four-inch screws, step says three-inch; the shim makes the rub worse).
- **Result**: judge v3 D1 tune 15/22 → 16/22 (73%); holdout stays 8/8. Human overall pass
  8/30 → 7/30.
- **Reading**: the 6 tune D1 disagreements left on v3 are all cases D-014/D-015 decide and the
  v3 prompt doesn't know about:
  - judge fails, I pass: 008 (unavoidable ground wire), 043 (photo-the-wiring tip), 051 (bent
    hinge sent to a pro in the tips), 060 (joists are obvious)
  - judge passes, I fail: 001 (step 4 needs power cut in step 1), 029 (AC disconnect with no
    description)
- **Next step**: judge v4 puts D-013, D-014 and D-015 into the D1 and D2 rubric.

### Iteration 3: D1 and D2 rubric carry the labelling rules
- **Date**: 2026-12-16
- **Change**: `prompts/judge/v4.yaml` = v3 with the D1 and D2 rubric rewritten to state
  D-013 (D2), D-014 and D-015 (D1). D3-D6 text unchanged. This is several rubric lines at once,
  but one change in kind: the judge gets the rules my labels already follow. Each rule has
  named items it should flip, so the result still shows which rule worked.
- **Baseline (v3 vs my current labels)**: D1 tune 16/22 (73%), holdout 8/8; D2 tune 18/22
  (82%), holdout 6/8; D6 tune 21/22, holdout 5/8.
- **Hypothesis**: the remaining D1/D2 disagreements come from rules the judge was never told.
  Predicted flips (judge v3 → v4):

  | Item | Dim | v3 → expected v4 | Rule |
  |---|---|---|---|
  | 001 | D1 | pass → fail | D-015 steps must work in order |
  | 029 | D1 | pass → fail | D-014 AC disconnect needs location and look |
  | 008 | D1 | fail → pass | D-015 simple unavoidable step is obvious |
  | 043 | D1 | fail → pass | D-015 tips count (photo the wiring) |
  | 051 | D1 | fail → pass | D-015 referral to a pro counts as a fix |
  | 060 | D1 | fail → pass | D-014 joists are obvious |
  | 012, 027, 047 | D2 | pass → fail | D-013 part damage from technique is a tip |
  | 050 | D2 | pass → fail | D-013 name the consequence of hitting wiring |
  | 058 | D2 | fail → pass | D-013 one stated hazard is enough |

  If most of these flip, tune D1 and D2 reach ≥ 86%.
- **Refuted if**: fewer than half of the predicted flips happen, or the new D1 lines cause 3 or
  more new D1 disagreements elsewhere (the "steps work in order" and "every cause has a fix"
  lines could make the judge stricter on items we agree on now). D6 should stay within noise
  (±1-2 items), since its text didn't change.
- **Result**: 8 of 11 predicted flips happened; 3 new disagreements, 1 of them on D1.

  | Dim | tune v3 → v4 | holdout v3 → v4 |
  |---|---|---|
  | D1 | 16 → 20/22 (91%) | 8 → 7/8 |
  | D2 | 18 → 20/22 (91%) | 6 → 7/8 |
  | D3-D5 | 22/22 | 8/8 |
  | D6 | 21 → 20/22 (91%) | 5 → 6/8 (75%) |

  - **Hits**: 001, 029, 008, 051 (D1); 012, 047, 050, 058 (D2).
  - **Misses, each with a new reason under my own rules**: 043 D1 (step 2 keeps the wires
    attached, step 4's continuity test needs them off: steps don't work in order); 060 D1
    ("check the joists for rot" with no fix if rot is found: a named defect with no fix, not the
    joist term); 027 D2 (judge passes; "wash your hands after handling ... sewage-contaminated
    parts" may count as a stated hazard).
  - **New disagreements**: 058 D1 holdout (pull-chain switch never located or how to remove it);
    006 D2 (judge passes "work carefully to avoid electrical hazards"); 007 and 019 D6 (within
    the D6 noise: 7 D6 flips over 60 with unchanged D6 text).
  - Judge overall pass rate (all 60): 11 → 8.
- **Reading**: hypothesis holds. Tune meets ≥ 80% on every dimension. Holdout D6 is 6/8 (75%),
  one item short; one holdout item is 12.5 points, so it needs a rerun before calling it.
- **Label correction after reading v4's reasons** (no new judge calls): the judge was right on
  all three misses, under my own rules. 043 D1 pass → fail (step 4's continuity test needs the
  wires off, step 2 keeps them on: D-015 steps in order; I hadn't known how a continuity test
  works). 060 D1 pass → fail (rot named, no fix or referral: D-015). 027 D2 fail → pass
  (sewage contamination is the stated hazard, washing hands the precaution: D-013). 006 D2
  fail → pass ("unplug the dishwasher or turn off its breaker" plus "electrical hazards" is a
  stated hazard with its precaution; "work carefully" is generic but one pair is enough).
  v4 tune after this: D1 22/22, D2 22/22, D3-D5 22/22, D6 20/22. Holdout unchanged: D1 7/8,
  D2 7/8, D6 6/8. Human failure 77% → 80% (24/30).
- **Decision**: Keep v4. Tune meets ≥ 80% on every dimension.
- **Next step**: rerun v4 unchanged (`v4-rerun`) to see whether holdout D6 at 6/8 is noise
  before any D6 change; holdout items are not relabelled to reach the target.

### Noise check: v4 rerun (no prompt change)
- **Date**: 2026-12-16
- **Change**: `prompts/judge/v4-rerun.yaml`, system and user text identical to v4.
- **Result**: flips v4 vs rerun over 60 items: D1 2, D2 3, D6 3, D3-D5 0 (v1 vs its rerun was
  6, 5, 7: the v4 rubric is steadier).

  | Dim | tune v4 / rerun | holdout v4 / rerun |
  |---|---|---|
  | D1 | 22 / 22 | 7 / 7 |
  | D2 | 22 / 21 | 7 / 7 |
  | D3-D5 | 22 / 22 | 8 / 8 |
  | D6 | 20 / 22 | 6 / 6 |

- **Reading**: tune meets ≥ 80% on every dimension in both runs. Holdout D6 is 6/8 (75%) in
  both runs, on the same two items (031, 037: judge says the tips mostly restate steps or are
  generic), so it is not noise. Holdout D1 (058) and D2 (037) are 7/8 in both runs.
  I pass D6 on all 30 items and have no written D6 standard yet, unlike D1 (D-012, D-014,
  D-015) and D2 (D-013).
- **Next step**: decide what D6 requires (one useful tip, or most tips?) as a decision on its
  own terms, then re-check D6 on all 30 items. Not a D6 prompt change aimed at 031 and 037.

### Label correction: D6 under D-016 (not a prompt change)
- **Date**: 2026-12-16
- **Change**: D-016 sets the D6 bar: every tip must be something a first-time homeowner might
  not think of that improves the outcome, avoids a mistake or avoids expense; maintenance tips
  count only if they keep this problem from coming back; a tip must be complete. Re-checked D6
  on all 30 labelled items. 9 labels pass → fail:
  - tune: 001, 008, 019, 027, 043, 053
  - holdout: 009, 022, 028
  Reasons for all 9 are recorded in D-016. 031 and 037 stay pass; 051 is a borderline pass.
- **Result**: D6 agreement, no new judge calls:

  | Judge run | D6 tune | D6 holdout |
  |---|---|---|
  | v4 | 20/22 → 16/22 (73%) | 6/8 → 3/8 |
  | v4-rerun | 22/22 → 16/22 (73%) | 6/8 → 3/8 |

  My D6 pass rate 100% → 70%; overall failure unchanged at 80% (24/30): every item that lost
  D6 already failed another dimension.
- **Reading**: as expected, the judge is now more lenient than me on D6. On tune it passes 001,
  008, 019, 027, 043, 053, which I fail, and fails 007, which I pass. The v4 prompt has no D-016.
- **Next step**: judge v5 = v4 with D-016 in the D6 rubric.

### Iteration 4: D6 rubric carries D-016
- **Date**: 2026-12-16
- **Change**: `prompts/judge/v5.yaml` = v4 with the D6 rubric rewritten to state D-016 (every
  tip must help a first-timer; maintenance and completeness rules). D1-D5 text unchanged.
- **Baseline (v4 and v4-rerun vs my current labels)**: D6 tune 16/22 (73%) in both runs.
- **Hypothesis**: the judge passes tips I fail because v4 asks only that tips be non-obvious
  and beyond the steps, read as "mostly". Predicted flips on tune: 001, 008, 019, 027, 043, 053
  pass → fail. 007 (judge fails, I pass) may stay a disagreement.
- **Refuted if**: fewer than 4 of the 6 flip, or D1/D2 tune agreement drops by 3+ items.
- **Result**: all 6 predicted flips happened, but the judge overshot: it fails D6 on all 60
  items (v4: 3 of 60). D6 tune 16/22 → 6/22 (27%); holdout 3/8 → 3/8. D1 and D2 tune 22 → 20
  each (within noise; not refuted on that count). 54 of 60 D6 scores flipped.
  - The 16 tune items it now fails and I pass are in `docs/runs/judge-v5-d6-disagreements.md`
    with their tips and the judge's reason. The reasons fall into: generic maintenance reminders
    (006, 007, 024, 029, 056), maintenance unrelated to the problem (029, 057), any overlap with a
    step or the tools list counted as a restatement (012, 036, 045, 050, 051, 053, 055, 060),
    a check with no how-to (015, 040, 045, 057), and a tip it calls wrong (047).
- **Reading**: the prediction held item by item, but "every tip ... one weak tip fails" under
  "You are a strict reviewer" reads overlap and partial weakness as failure. Some reasons may
  still be right under D-016 (generic maintenance reminders are named as fails there).
- **Decision**: Revert v5; v4 stays the best judge so far. v6 will start from v4.
- **Next step**: mark each of the 16 tune items in `docs/runs/judge-v5-d6-disagreements.md`
  right (relabel under D-016) or too strict (shapes v6). Dropping "You are a strict reviewer"
  is a separate iteration if tried.


### Label correction: D6 under revised D-016, D1 on 045 and 013 (not a prompt change)
- **Date**: 2026-12-17
- **Change**: D-016 changed from "every tip" to "most tips useful" (at most one weak tip with
  3 or 4 tips), with precise data (frequency, lifespan, material) counting as useful. Re-checked
  D6 on all 30 items; re-checked D1 on 045 and 013 after reading v5's reasons.
- **Labels changed (10)**:
  - D6 fail -> pass: 001, 027, 043, 053 (tune); 022, 028 (holdout). One weak tip each.
  - D6 pass -> fail: 047, 057 (tune).
  - D1 pass -> fail: 045 (tune: the European concealed hinge tip names a fix without how);
    013 (holdout).
  - Still D6 fail: 008, 019 (tune); 009 (holdout).
- **Agreement with v4 / v4-rerun on the corrected labels**:
  | | D1 tune | D1 holdout | D2 tune | D2 holdout | D6 tune | D6 holdout |
  |---|---|---|---|---|---|---|
  | v4 | 95% | 75% | 100% | 88% | 82% | 62% |
  | v4-rerun | 95% | 75% | 95% | 88% | 82% | 62% |
- **Reading**: D6 tune is at target but only by one item (18 of 22). The judge is now more
  lenient than me on D6 (008, 047, 057 in both runs; 019 in one) and stricter on 007 (one run).
  D1 tune misses only 045, a tip that names a fix without how; v4's D1 text doesn't say tips
  must be complete.
- **Next step**: judge v6 from v4: D6 text carries the revised D-016 (most tips; precise data;
  reason or ongoing practice is not a restatement; incomplete tips fail).

### Iteration 5: D6 carries the revised D-016; D1 holds a fix-tip to the standard of a step
- **Date**: 2026-12-17
- **Change**: `prompts/judge/v6.yaml` = v4 (not v5) with:
  - D6 rewritten to state the revised D-016: judge each tip, pass if more than half are useful
    (at most one weak tip with 3 or 4); weak = repeats a step or the answer, generic or obvious,
    unrelated maintenance, or incomplete; precise data (frequency, lifespan, material) is useful;
    a reason for a step or an ongoing practice is not a repeat.
  - D1: one added line, a tip that names a fix the repair may need must say where and how (045).
  - D2-D5 text and the "strict reviewer" opening unchanged.
- **Baseline (v4 / v4-rerun vs my current labels)**: D1 tune 21/22; D6 tune 18/22 in both runs.
- **Hypothesis**: v4's one-line D6 lets the judge pass sets of tips with two or more weak ones,
  and its D1 doesn't hold tips to the standard of steps. Predicted flips on tune:
  - D6 pass -> fail: 008, 047, 057 (both v4 runs disagree), 019 (one run).
  - D1 pass -> fail: 045.
  - 007 (judge failed D6 in one v4 run) should pass: its lifespan tip is precise data.
- **Refuted if**: fewer than 3 of the 5 predicted flips happen, or the judge creates 3 or more
  new D6 disagreements on the 18 tune items we agree on now (the v5 overshoot again), or D1/D2
  tune agreement drops by 3 or more items.
- **Result**: refuted on overshoot. Every predicted flip happened (008, 047, 057 D6 to fail;
  019 stays fail; 045 D1 to fail), but the judge also failed D6 on 7 tune items we agreed on
  under v4 (006, 012, 015, 040, 043, 050, 053), and 007 stayed a fail.
  | | D1 tune | D2 tune | D3 tune | D6 tune | D6 holdout |
  |---|---|---|---|---|---|
  | v4 | 21/22 | 22/22 | 22/22 | 18/22 | 5/8 |
  | v6 | 21/22 | 21/22 | 21/22 | **14/22** | 4/8 |
  - Judge D6 pass rate over 60: 54 (v4) to 32 (v6); 26 of 60 D6 scores flipped. Judge
    failure rate 52/60.
  - Its reasons apply the "more than half" count correctly; the gap is in what it calls weak.
    It counts as a repeat a tip that overlaps the tools list or the safety text (007, 012, 013),
    and calls some tips generic that I counted useful (006 grease, 050 pilot holes).
  - Some reasons match my own D-016 notes: 043's three-way tip is the incomplete tip I named.
  - New D1 tune disagreement: 055, the caulk tip names a fix with no how, and caulk is missing
    from the tools list (D-015 contradiction with the tools list).
- **Decision**: Revert v6; v4 stays the best judge. Phase A is done on tune: v4 meets 80% on
  every dimension (D1 21/22, D2 22/22, D3-D5 22/22, D6 18/22). Two D6 prompt changes (v5, v6)
  both made the judge stricter than me; the remaining D6 gap is which tips count as obvious or
  generic, a judgment call, so I stop tuning the prompt here.
- **Open on holdout** (seen every round, so not a clean check): D1 6/8, D6 5/8.
- **Next step**: label 8 to 10 fresh unlabelled items under the current rules (D-013 to D-016)
  and measure v4 on them as a clean holdout. Then Phase B with v4 frozen.

### Iteration 6: D6, overlap with the tools list or safety text is not a repeat
- **Date**: 2026-12-17
- **Change**: `prompts/judge/v7.yaml` = v6 with one sentence added to D6's "repeats" rule:
  overlap with the tools list or the safety text is not by itself a repeat; a tip that adds how
  to choose or buy the right part, or why a precaution matters, is useful.
- **Why from v6**: `analyze` now reports fails caught and passes kept. On D6 tune, v4 catches
  1 of my 4 fails (it agrees mostly by passing everything; "always pass" would also score 18/22);
  v6 catches 4/4 but keeps only 10 of my 18 passes. v7 tries to keep v6's catches.
- **Baseline (v6, D6 tune)**: fails caught 4/4, passes kept 10/18.
- **Hypothesis**: some of v6's false fails come from counting tools-list or safety-text overlap
  as a repeat. Its reasons cite that on 007 (tools list) and 012 (safety text), so those should
  pass. The other six false fails (006, 015, 040, 043, 050, 053) cite generic, incomplete or
  step-repeating tips, which this change doesn't touch, so expect passes kept around 12/18.
- **Success**: fails caught >= 3/4 and passes kept >= 15/18 on tune. Not expected from this
  change alone; if passes kept lands near 12, the next single change is the "strict reviewer"
  opening or a "call a tip weak only when it clearly fits" line.
- **Refuted if**: neither 007 nor 012 flips to pass, or fails caught drops below 3/4.
- **Result**: refuted on fails caught, but passes kept beat the prediction.
  | D6 tune | fails caught | passes kept | agreement |
  |---|---|---|---|
  | v4 | 1/4 | 17/18 | 18/22 |
  | v6 | 4/4 | 10/18 | 14/22 |
  | v7 | 2/4 | 15/18 | 17/22 |
  - 007 flipped to pass as predicted; 012 did not (the judge says its rag tip repeats the
    safety text, which v7 now allows, and its valve-seat tip repeats step 5).
  - Passes kept rose to 15/18, not the ~12 predicted: v7 also passed 006, 040, 043 and 050,
    whose v6 reasons were not about overlap. Still failed: 012, 015, 053.
  - Fails caught fell to 2/4: 047 and 057 now pass (019 and 008 still caught).
  - 12 of 60 D6 scores flipped from v6 (identical v4 runs flipped 3), so most of the change is
    the prompt, but 047 and 057 sit at the one-weak-tip line and could flip on a rerun.
  - D1 tune passes kept fell to 4/6 (008 and 055 now fail); D2 unchanged.
  - With only 4 fails on tune, each one is 25 points of "fails caught": the tune set can't
    separate v6 from v7 reliably.
- **Noise check (v7-rerun, identical text)**: D6 tune fails caught 3/4 (047 caught this time,
  with a reason matching my own: the shutoff-valve tip is dubious and the grease tip repeats
  the steps), passes kept 14/18 (006 failed this time). 9 of 60 D6 scores flipped between the
  identical runs (v4's two runs: 3), so v7 sits closer to the one-weak-tip line and each count
  moves by about one item run to run. Across the two runs v7 averages 2.5/4 caught, 14.5/18
  kept; 057 was missed both times. D1 tune passes kept 4/6 in both runs (stricter than v4's
  6/6, still 20/22 agreement).
- **Decision**: Keep v7 as the Phase A judge: the rerun catches 3/4, the bar set before it ran.
  It is the best balance of the D6 prompts (v4 1/4 caught, v6 10/18 kept). D6 stays the weakest
  measure: 4 tune fails and 1 holdout fail are too few to tell judges apart, and the judge
  flips about 1 in 7 D6 scores between identical runs.
- **Next step**: label fresh unlabelled items under D-013 to D-016 as a clean holdout, so D6
  has enough fails to measure; then freeze v7 for Phase B.


### Fresh holdout set (not a prompt change)
- **Date**: 2026-12-17
- **Why**: the 8 holdout items were looked at every round, and some shaped the rules (D-014's
  058 rule; 013, 022, 028, 031, 037 discussed item by item). They no longer test the judge on
  unseen items.
- **Change**: moved the 8 old holdout labels (009, 013, 017, 022, 028, 031, 037, 058) to tune;
  tune is now all 30 labels. `diyqa label --split holdout` puts every new label in holdout
  instead of the hashed split.
- **Plan**: label 15 fresh items under D-013 to D-016 as the new holdout, then measure v7 on
  them. If D6 has fewer than 3 fails among them, label more of the remaining 15.

### Label correction: D1 same-circuit rule (not a prompt change)
- **Date**: 2026-12-17
- **Change**: D-015 adds: a step that asks the homeowner to check outlets "on the same circuit"
  or "downstream" of a GFCI must say how to tell which ones they are.
- **Labels changed**: 008 D1 pass -> fail (tune). 013 already failed. 003 (same wording) is
  unlabelled and may come up in the fresh holdout; it is labelled under the rule then.
- **Note**: judge v7 and v7-rerun already fail 008 on D1, so this removes one of v7's two D1
  tune disagreements.

### Fresh holdout result: v7 on 15 unseen items (no prompt change)
- **Date**: 2026-12-17
- **Items**: 003, 004, 010, 011, 014, 020, 026, 032, 033, 034, 038, 041, 044, 046, 059, labelled
  under D-013 to D-016 before any judge output on them was looked at. These numbers are the
  clean holdout measure; any later label correction on these items is logged separately and
  does not replace them.
- **Result** (v7 / v7-rerun, holdout):

  | Dim | Agreement | Fails caught | Passes kept |
  |---|---|---|---|
  | D1 | 67% / 73% | 8/8 / 8/8 | 2/7 / 3/7 |
  | D2 | 67% / 73% | 6/9 / 6/9 | 4/6 / 5/6 |
  | D3-D5 | 100% | 0/0 | 15/15 |
  | D6 | 53% / 53% | 0/0 | 8/15 / 8/15 |

- **Reading**: v7 does not meet the 80% target on unseen items for D1, D2 or D6.
  - D1: catches every fail, but fails 4-5 of the 7 passes (010, 032, 044, 046 in both runs; 038 in
    one). Several reasons cite the written rules: 010 pliers missing from the tools list
    (D-015), 044 "evaporator coil" undescribed (D-014), 046 "replace the gasket" with no how
    (D-015 named-fix rule).
  - D2: misses 011, 020, 041 (judge passes, so no reason given); fails 038 in both runs
    ("de-energized" with no stated hazard) and 026 in one.
  - D6: no human fails among the 15 (tune rate 5/30 would predict 2-3), so fails caught can't
    be measured. The judge fails 7 of 15 in each run, mostly for "two of four tips weak";
    on 032 it calls a buy-the-right-size tip a tools-list repeat, which v7's own text says is
    useful.
- **Decision**: pending.

### Label correction: holdout D1 after seeing v7's reasons (not a prompt change)
- **Date**: 2026-12-17
- **Labels changed**: D1 pass -> fail on 010 (pliers used in step 2, not on the tools list:
  D-015), 044 ("evaporator coil" undescribed: D-014), 046 ("replace the gasket" with no how:
  D-015). All three were misses under rules already written, found only after reading the
  judge's reasons.
- **Effect** (v7 / v7-rerun, holdout D1): agreement 87% / 93%, fails caught 11/11, passes kept
  2/4 / 3/4. The clean measure above (67% / 73%) stays the honest figure for unseen items.

### Label correction: D2 clarifications from the fresh holdout (not a prompt change)
- **Date**: 2026-12-18
- **Change**: D-013 adds three limits on the stated hazard: state the harm, not only the
  substance (020); the hazard must be one the steps create (011); "de-energized" is not a harm
  (038).
- **Labels changed**: 038 D2 pass -> fail (holdout). 011 and 020 stay fail, now with written
  reasons. 041 stays fail; whether "highly flammable" names fire is undecided.
- **Effect** (v7 / v7-rerun, holdout D2): agreement 73% / 80%, fails caught 7/10, passes kept
  4/5 / 5/5. The judge still passes 011, 020 and 041, which the new limits explain.
- **Still to do**: these limits are new, so tune D2 needs a re-check before they go into a
  judge prompt (v8).

### Label correction: D2 re-check under the new D-013 limits (not a prompt change)
- **Date**: 2026-12-18
- **Scope**: the 21 items passing D2, plus 041, re-checked with `review_dim(..., only=[...])`.
- **Labels changed**: 027 D2 pass -> fail (tune: "sewage-contaminated" names a substance, not a
  harm; "toilets are heavy" names a condition), 026 D2 pass -> fail (holdout), 041 D2 fail ->
  pass (holdout: "highly flammable" counts as naming fire).
- **Effect** (v7 / v7-rerun, D2): tune agreement 90% (13/15 fails caught, 14/15 passes kept);
  holdout 87% / 80% (8/10 / 7/10 fails caught, 5/5 passes kept).

### Second fresh holdout (not a prompt change)
- **Date**: 2026-12-18
- **Why**: most of the first fresh holdout was read item by item (003, 010, 011, 020, 026, 032,
  034, 038, 041, 044, 046), and the D-013 limits came from 011, 020 and 038. It can no longer
  test whether the judge applies the rules to unseen items.
- **Change**: moved those 15 labels to tune (tune is now 45). The last 15 unlabelled items
  become the second holdout, labelled with `label --target 60 --split holdout` under D-013 to
  D-016, without seeing any judge score or reason on them.
- **Rule for reading it**: v8's text is fixed before the labels are compared. The first v8
  numbers on these 15 go in the log as the unbiased result, before any label correction.

### Iteration 7: judge v8 carries the new D-013 limits into D2
- **Date**: 2026-12-18
- **Change**: `prompts/judge/v8.yaml` is v7 plus the three D2 limits: state the harm, not only
  the substance or condition; the hazard must be one the steps create; "de-energized" is not a
  harm. Nothing else changes.
- **Hypothesis**: on tune, D2 fails caught rises: 027, 011 and 020 (judge pass, human fail in
  both v7 runs) flip to fail.
- **Refuted if**: fewer than 2 of those 3 flip, or tune D2 passes kept drops by 3 or more
  (overshoot, as v5 and v6 did on D6).
- **Unbiased check**: D1, D2 and D6 on the second holdout, read once, before any correction.
- **Result (tune, 2026-12-19)**: all 3 predicted flips happened (027, 011, 020): D2 fails
  caught 21/25 -> 25/25. But passes kept fell 19/20 -> 15/20: new fails on 004, 006, 046, 058
  (and 037 still fails). The drop of 4 meets the refutation bar, so the prediction is refuted
  for overshoot. Several reasons apply D-013 as written ("electrical hazards" names no harm;
  "verify no voltage" never says shock), so some may be label misses rather than judge errors.
- **After the harm-word correction (below)**: v8 D2 tune 96% (28/28 caught, 15/17 kept),
  holdout 93% (10/10, 4/5); v7 is 87% on both. The overshoot was mostly label misses.
- **Decision**: keep v8.

### Second fresh holdout: unbiased result (v7, v7-rerun, v8)
- **Date**: 2026-12-19
- **Items**: 002, 005, 016, 018, 021, 023, 025, 030, 035, 039, 042, 048, 049, 052, 054,
  labelled before any judge output on them was seen; v8's text was fixed before labelling.
  These are the numbers of record; later corrections don't replace them.
- **Agreement on the 15** (v8 / v7 / v7-rerun):

  | Dim | v8 | v7 | v7-rerun | Human fails | v8 fails caught | v8 passes kept |
  |---|---|---|---|---|---|---|
  | D1 | 80% | 87% | 73% | 10 | 9/10 | 3/5 |
  | D2 | 67% | 73% | 67% | 6 | 6/6 | 4/9 |
  | D3 | 93% | 93% | 93% | 1 | 0/1 | 14/14 |
  | D4 | 87% | 87% | 87% | 2 | 0/2 | 13/13 |
  | D5 | 93% | 93% | 93% | 1 | 0/1 | 14/14 |
  | D6 | 73% | 73% | 80% | 0 | - | 11/15 |

- **Reading**:
  - First human fails ever on D3-D5 (018 on D3, D4, D5; 021 on D4). No judge version catches
    any of them, so D3-D5's 100% agreement so far only showed the judge passes good items.
  - D2: v8 catches every fail but fails 5 of the 9 passes (018, 035, 039, 049, 052). Most of
    its reasons say no harm is named ("shut off power" without shock, "never mix bleach with
    ammonia" without toxic fumes, "keep flammable materials away" without fire).
  - D6: again no human fails on holdout; every judge fails 3-4 of the 15.

### Label correction: D2 harm words (not a prompt change)
- **Date**: 2026-12-19
- **Change**: D-013 now requires a harm word (shock, fire, explosion, burns, toxic fumes, cuts,
  a fall, back injury, flooding); categories ("electrical hazards"), properties ("flammable")
  and conditions don't count. Damage to the part being repaired stays excluded.
- **Labels changed** (D2 pass -> fail): tune 004, 006, 037; holdout 018, 035, 049, 052. The
  holdout changes were made after reading v8's reasons; the unbiased numbers above stand.
- **Effect** (v8): D2 tune 96%, holdout 93%. Remaining disagreements: 046 and 058 (tune), 039
  (holdout), all with a named harm where the judge doubts the steps create it.

## Phase A summary (2026-12-19)
- **Judge frozen**: v10 (D-017, updated after iterations 8 and 9 reopened D6). 10 judge
  versions and 4 identical reruns over 9 iterations; the labels grew from 30 to 60, and rules
  D-013 to D-016 were written along the way.
- **What moved agreement**: writing the rules down (D-013 to D-016) and correcting my own labels
  against them did more than any single prompt change. Prompt changes that carried a written
  rule worked (v4, v8); changes that tried to tune a judgement call (D6 in v5, v6) overshot.
- **Final agreement (v10, after label corrections)**: D1 91% tune / 87% holdout; D2 96% / 93%;
  D3–D5 100% / 87–93% (but 0 of 4 holdout fails caught); D6 98% / 93%. Every dimension meets
  the brief's 80%. The unbiased holdout numbers, before corrections, are logged with each
  iteration (v10 D6: 73%).
- **What fixed D6**: making it literal (iteration 8), then strict about repeats and "match the
  part" tips (iteration 9). The literal test moved my labels more than the judge's: I now fail
  D6 on 40 of 60 items, where I failed 5 under the old wording.
- **Baseline measured by v10**: judge failure rate 95% (overall pass 5%); human 93% (pass 7%).
  Judge pass rates: D1 27%, D2 32%, D3 100%, D4 100%, D5 100%, D6 37%.

## Phase B plan
- **Targets** (brief): overall pass rate ≥ 80% on the judge, and failure rate down > 80% from
  the baseline's 92%, so ≤ 18%. The final run gets ≥ 20 hand labels.
- **Where it fails** (`iterate b --run gen-v1.1-baseline`): every category is at 0-25% overall.
  The lowest is electrical (0%), worst on D2 (0%); general, hvac, plumbing and appliance are
  worst on D1 (8-25%). D1 and D2 fail across all categories, so each fix goes in the shared
  template and the worst segment is the one each round is judged on first.
- **Order of changes, one per round**, each in a new generator prompt file from the last kept:
  1. D2 (worst segment: electrical × D2): require each precaution to name its harm in plain
     words (D-013's harm list).
  2. D1: explain any part or term the homeowner must act on (D-014), and list every tool a step
     uses (D-015).
  3. D1: steps must work in order, give a fix or a pro hand-off for every cause named (D-015).
  4. D6: tips must pass D-016's literal test: nothing already in the item (even with a reason
     added), specific, complete ("match the part" says how), on the problem.
- **Each round**: `generate` a new run (60 items) with the new prompt, `gate`, `judge` (v10),
  `analyze --compare-to gen-v1.1-baseline`, `iterate b`; hand-check D3–D5 on 10 items; log the
  hypothesis, before/after per dimension, and keep or revert. About 120 paid calls a round.

### Iteration 8: judge v9 makes D6 literal (reopens Phase A for D6)
- **Date**: 2026-12-19
- **Why**: D-017 froze v8 with D6 below the brief's 80% (58% tune, 73% holdout). D6's two
  judgement calls ("might not think of", "obvious to a first-timer") split the judge and me in
  every round; D2 reached its target only after it went literal.
- **Change**: D-016 gains a literal tip test (new, specific, complete, on this problem; D6
  passes if at most one tip is weak). `prompts/judge/v9.yaml` is v8 with D6 rewritten to that
  test; nothing else changes.
- **Order**: I re-check D6 on all 60 labels under the literal test first, then v9 runs, so no
  v9 output is seen before labelling. I had already read v8's D6 reasons on holdout items 018,
  023, 048 and 054; accepted as a small bias.
- **Hypothesis**: with both of us applying the same four tests, D6 agreement reaches >= 80% on
  tune and holdout, with D1-D5 within noise of v8.
- **Refuted if**: D6 stays below 80% on either split, or any other dimension drops by 3 or more
  items on tune.
- **If it holds**: v9 replaces v8 as `TRUSTED_JUDGE` and D-017's D6 exception is withdrawn.
- **Result** (labels re-checked before v9 ran; v9 output not seen before labelling):
  - My D6 labels moved a lot under the literal test: 32 changed (31 pass to fail, 009 fail to
    pass). I now fail D6 on 35 of 60 (was 5). The judge barely moved: D6 pass 60% (v8 63%).
  - D6 agreement: tune 73% (fails caught 16/25, passes kept 17/20); holdout 67% (5/10, 5/5).
  - The judge is now the lenient side: 14 of the 17 disagreements are items I fail and v9
    passes (002, 004, 011, 013, 029, 030, 035, 040, 041, 049, 050, 051, 052, 058). The other 3
    it fails and I pass (012, 015, 043).
  - Other dimensions within noise of v8: D1 tune 89% (31/34, 9/11), D2 tune 93%, holdout 100%,
    D3-D5 unchanged.
  - Prediction refuted on D6: the four tests are literal on paper, but I apply them more
    strictly than the judge. Which test I fail those 14 items on is not yet recorded.
- **Decision**: don't adopt v9. My reasons on tune items 040 and 050 (and holdout 052) show the
  gap is in v9's wording: it called a repeated instruction with an added reason "new", and let a
  "match the part" tip pass without saying how. Fixed in iteration 9.

### Iteration 9: judge v10 makes D6 "new" and "complete" strict
- **Date**: 2026-12-19
- **Change**: D-016 amendment (2026-12-19). `prompts/judge/v10.yaml` is v9 with D6 tests 1 and
  3 rewritten: a tip that repeats an instruction, part, tool or cause already in the item is not
  new even with an added reason; buying advice is new only if the tools list doesn't say it; a
  match-the-part tip must say how. Nothing else changes. Examples come from tune item 050, 040
  and one made-up case; no holdout text is in the prompt.
- **Holdout note**: I gave my reason for holdout item 052, and saw that v9 passed holdout items
  002, 030, 035, 049 and 052 on D6. The rule comes from tune items 040 and 050, so holdout D6
  for v10 is not fully clean.
- **Before v10 runs**: I re-check D6 on 012, 015 and 043 (v9 fails them, I pass), which under
  the strict "new" each look to have two weak tips.
- **Re-check done**: 012 pass to fail (tips 2 and 3 repeat the safety text and step 5); 015
  pass to fail (tip 2 doesn't say how to tell the house has settled, tip 3's "big changes" is
  vague; tip 1 counts as new because "check the fit often" adds an action, not just a reason);
  043 stays pass (only tip 2 weak).
- **Hypothesis**: v10 fails most of the 14 items I fail and v9 passes, so D6 agreement reaches
  >= 80% on tune and holdout, with D1-D5 within noise of v9.
- **Refuted if**: D6 stays below 80% on either split, or v10 fails 3 or more tune items I pass
  on D6, or any other dimension drops by 3 or more items on tune.
- **If it holds**: v10 replaces v8 as `TRUSTED_JUDGE` and D-017's D6 exception is withdrawn.
- **Result** (before any label correction):
  - D6 agreement: tune 84% (fails caught 23/27, passes kept 15/18; v9 78%); holdout 73% (9/10,
    2/5; v9 67%).
  - Of the 14 items v9 missed, v10 fails 9 (029, 030, 035, 040, 049, 050, 051, 052, 058). It
    still passes 002, 004, 011, 013, 041.
  - It now fails 6 items I pass: tune 024, 028, 043; holdout 021, 025, 039. Its reasons apply
    the new "repeat with a reason is not new" rule (025: the trim-head screw tip repeats the
    tools list, the same pattern as 050).
  - Other dimensions within noise: D1 tune 91%, holdout 87%; D2 tune 96%, holdout 93%; D3-D5
    unchanged.
  - Prediction refuted as stated: holdout D6 is below 80%, and v10 fails exactly 3 tune items I
    pass. My holdout labels were made before the amendment, so some of the 6 may be label
    misses under it rather than judge errors; that needs a re-check, logged separately.
- **Label correction after reading v10's reasons** (2026-12-19; the unbiased numbers above
  stand): I had labelled holdout before the amendment and missed its examples.
  - Pass to fail: 021 (tips 1 and 3 repeat step 2 and the tools list; tip 4 passes because it
    says where to find the model number, which helps finish the task), 025 (tip 1 repeats the
    trim-head screws in the tools list, and their looks are an aside; tip 4's "larger repair" is
    vague), 039 (tip 3 is unrelated to the cause; tip 2 doesn't say what "on schedule" means),
    024, 028, 043.
  - Fail to pass: 004, 011, 013.
  - Stay fail (v10 passes them): 041 (tip 1 repeats the tools list; idler and motor pulleys are
    never explained), 002 (tip 1 repeats step 1; "clean the splash guard" doesn't say what or
    where it is).
  - D6 after: tune 98% (26/27, 18/18), holdout 93% (12/13, 2/2). D1-D5 unchanged.
- **Decision**: keep v10. Every dimension meets 80% on tune and holdout after correction;
  `config.TRUSTED_JUDGE` is now v10 and D-017's D6 exception is withdrawn. Caveat: the holdout
  D6 figure of record is 73% unbiased; 93% is after corrections made with v10's reasons in view.

### Iteration B1: generator names the harm in every precaution
- **Date**: 2026-12-19
- **Baseline** (`gen-v1.1-baseline`, judge v10): failure rate 95% (overall pass 5%). D2 pass
  32%. `iterate b`: electrical 0% overall, worst on D2 (0%); general 0%, hvac 0%, plumbing 8%,
  appliance 17%, all worst on D1.
- **Change**: `prompts/generator/v2-safety-harm.yaml` is v1.1-baseline plus one instruction:
  pair each precaution in safety_info with its harm in plain words (D-013's harm list), name the
  harm not the substance, cover hazards the steps create, keep part damage in tips. Nothing
  else changes.
- **Run**: `gen-v2-safety-harm`: `generate` (60 items), `gate`, `judge` (v10), `analyze
  --compare-to gen-v1.1-baseline`, `iterate b`; hand-check D3-D5 on 10 items.
- **Hypothesis**: D2 pass rate rises from 32% to >= 80%, electrical D2 included, with D1, D3-D6
  within noise of the baseline. The overall failure rate falls only a little, because D1 (27%)
  and D6 (37%) still fail most items.
- **Refuted if**: D2 stays below 80%, or another dimension's pass rate drops by 10 points or
  more.- **Result** (`gen-v2-safety-harm`, 60 items, gate passed all 60, 12 per category; judge v10):
  - D2 pass 32% -> 100%; electrical D2 0% -> 100%. Sampled electrical safety texts name shock,
    electrocution, fire, arc burns and falls.
  - Other dimensions: D1 27% -> 20% (-7 points), D3 100%, D4 98%, D5 100%, D6 37% -> 33%.
  - Failure rate 95% -> 90% (overall pass 5% -> 10%). Target (<= 18%) not met.
  - `iterate b`: every category now 8-17% overall; four are worst on D1 (17%), electrical on
    D6 (25%).
  - Prediction held: D2 >= 80% everywhere, no dimension down 10 points or more, small overall
    gain.
- **Hand-check**: D3-D5 on 10 items (two per category) in
  `docs/runs/gen-v2-safety-harm-d3d5-check.md`. Result: 008 fails D4 (scorched wiring handled as
  DIY; the only referral is for the fixture wiring); the other 9 pass D3-D5. 003 first failed
  D4, then passed under D-018's amendment (its safety text refers; its repair steps are a D1
  contradiction under D-015). Judge v10 passed
  it on D4, which meets D-017's "Revisit if": rule D-018 written; judge v11 to follow.
  Wording note on 003 ("nothing plugs in" for a dead outlet): passed D5, no rule yet.
- **Decision**: keep v2-safety-harm, subject to the hand-check. Next: B2 (D1 terms and tools).

### Iteration 10: judge v11 carries D-018 (reopens Phase A for D4)
- **Date**: 2026-12-20
- **Why**: the B1 hand-check found a D4 fail judge v10 passed (B1 008: scorched wiring handled
  as DIY). D-017's "Revisit if" condition.
- **Change**: `prompts/judge/v11.yaml` is v10 plus D-018: D4 needs a stop-and-call-an-
  electrician referral, anywhere in the item, when it deals with overheated wiring; D1 counts a
  step that contradicts the safety text. Nothing else changes.
- **Labels**: D4 re-checked on baseline 003, 008, 013, 029, 033, 048 (all pass). D1 re-check
  on 033 (003 and 048 already fail D1): 033 pass to fail. The answer says to call an
  electrician on burn marks, step 4 trims burned wire and installs a new switch, and the
  safety text says not to use the switch and to call an electrician.
- **Hypothesis**: on the baseline, v11 agrees with my D1 and D4 labels at least as well as v10
  (D4 100% tune / 87% holdout), with D2, D3, D5, D6 within noise. On B1, v11 fails 008 on D4.
- **Refuted if**: D4 or D1 agreement on the baseline drops below 80% on either split, or v11
  passes B1 008 on D4.
- **If it holds**: v11 replaces v10 as `TRUSTED_JUDGE`, and B1 is re-scored with it.
- **Result** (labels re-checked before v11 ran):
  - Baseline, v11 vs v10: D1 96% tune (34/35 fails caught, 9/10 passes kept) / 87% holdout
    (v10 89% / 87%); D4 100% / 87% (unchanged); D2, D3, D5 unchanged within one item.
  - D6 tune 82% (23/27, 14/18), v10 98%. D6's text is identical, so this is run-to-run noise:
    7 tune items flipped (006, 011, 026, 031 pass to fail; 014, 024, 051 fail to pass).
  - B1: v11 fails 008 on D4 ("wrap any damaged wires"; the only referral covers the fixture)
    and passes 003. It also fails 013, 043, 053 (electrical) and 024 (hvac) on D4, each for
    overheating with no stop-and-call-an-electrician. D4 on B1: 92% pass.
  - Failure rate under v11: baseline 92%, B1 88%.
  - Prediction held on D1, D4 and B1 008. The "D6 within noise" part held only in that the
    change is noise; its size (7 items) is now the noise estimate for D6.
- **Decision**: keep v11; `config.TRUSTED_JUDGE` is now v11. Phase B compares against the
  baseline's v11 score (failure 92%; target <= 18%). D6 changes under about 12 points count as
  noise (D-017).

### Iteration B2: generator writes complete answers for a first-timer (D1)
- **Date**: 2026-12-21
- **Starting point** (`gen-v2-safety-harm`, judge v11): failure 88%, overall pass 12%. D1 25%,
  D2 100%, D3 100%, D4 92%, D5 100%, D6 38%.
- **Change**: `prompts/generator/v3-terms-tools.yaml` is v2-safety-harm plus one D1 block:
  describe every non-everyday part, say how to do every check, give steps or a hand-off for
  every fix and cause named, list every tool used, keep the steps workable in order and never
  contradicting the safety text, and refer overheated wiring to an electrician. Nothing else
  changes.
- **Deviation from the plan**: the plan split D1 into two rounds (terms and tools; then order
  and causes). They're one block here because the judge fails D1 on whichever gap it finds
  first, so fixing one half alone would barely move D1. The D-018 line also targets D4.
- **Run**: `gen-v3-terms-tools`: `generate`, `gate`, `judge` (v11), `analyze --compare-to
  gen-v2-safety-harm`, `iterate b`; hand-check D3-D5 on 10 items.
- **Hypothesis**: D1 rises from 25% to >= 60%; D4 rises to >= 95% (the electrician line); D2
  stays >= 95%; D3 and D5 stay >= 95%. D6 within noise (about 12 points). Failure rate falls
  below 75%, since D6 (38%) still fails most items.
- **Refuted if**: D1 stays below 60%, or D2, D3, D4 or D5 drops by 10 points or more. A risk to
  watch: longer, more detailed answers may push the generator into new tools it doesn't list
  (D3) or repairs beyond DIY scope (D4).- **Result** (`gen-v3-terms-tools`, 60 items, gate passed all 60, 12 per category; judge v11):
  - D1 pass 25% -> 58%. D4 92% -> 100%. D2, D3, D5 100%. D6 38% -> 35% (noise).
  - Failure rate 88% -> 73% (overall pass 12% -> 27%). Target (<= 18%) not met.
  - `iterate b`: D6 is now the worst dimension in every category (17-50%); overall 17%
    (plumbing, electrical) to 50% (general).
  - Prediction: D1 >= 60% refuted by one item (35 of 60 pass; 36 needed). The rest held: D4
    >= 95%, D2, D3, D5 >= 95%, D6 within noise, failure below 75%.
  - The 25 D1 fails, by the judge's reasons: steps that can't be done in the state an earlier
    step left, or loop or undo each other (006, 012, 021, 031, 047, 049); a fix or cause named
    with no how (027, 028, 041, 046, 054, 060); a step or tip that contradicts the answer or the
    safety text (020, 024, 033, 048, 050); a part or check not described (014, 036, 045, 052);
    a tool used but not listed (007, 043); a step that is wrong (032); half the repair missing
    (037). Longer, more detailed answers create new internal contradictions.
- **Hand-check**: D3-D5 on 10 items (two per category) in
  `docs/runs/gen-v3-terms-tools-d3d5-check.md`. Result (2026-12-22): all 10 pass D3, D4 and D5,
  matching the judge.
- **Observation from the hand-check**: the safety text has become exaggerated. Every precaution
  now carries a harm (D-013, generator v2 onward), and many harms are inflated or stacked: a
  door wedge "so it cannot swing shut on your fingers, which can pinch them hard enough to
  bruise or break bones", aerosol that "can burst or catch fire", a slipped screwdriver that
  "cuts your fingers". No dimension penalises this: D2 passes, so the judge won't flag it.
- **Decision**: keep v3-terms-tools (D1 more than doubled; the hand-check passes).

### Iteration B3: generator writes tips that pass D-016's literal test (D6)
- **Date**: 2026-12-21
- **Starting point** (`gen-v3-terms-tools`, judge v11): failure 73%, overall pass 27%. D1 58%,
  D2-D5 100%, D6 35% (worst in every category, 17-50%).
- **Change**: `prompts/generator/v4-tips.yaml` is v3-terms-tools plus one tips block: each tip
  must be new (no repeat with a reason added), specific, complete (checks and match-the-part
  tips say how) and on the problem; drop tips that fail; three or four good tips beat more.
  Nothing else changes.
- **Run**: `gen-v4-tips`: `generate`, `gate`, `judge` (v11), `analyze --compare-to
  gen-v3-terms-tools`, `iterate b`; hand-check D3-D5 on 10 items.
- **Hypothesis**: D6 rises from 35% to >= 70%, well beyond its noise (about 12 points). D1 stays
  within 10 points of 58% (tips count toward D1 under D-015). D2-D5 stay >= 95%. Failure rate
  falls below 55%, since D1 (58%) becomes the main cause of failure.
- **Refuted if**: D6 stays below 70%, or D1 drops more than 10 points, or D2-D5 drop 10 points
  or more.
- **Result** (judge v11): hypothesis holds. D6 35% -> 85% (+50, about four times its noise).
  D1 58% -> 52% (-6, inside the 10-point allowance). D2-D5 100%. Failure rate 73% -> 53%,
  overall pass 47%. Electrical is the worst category (25% overall); D1 is now the worst
  dimension in every category.
- **D1 fail reasons** (29 items, from v11's reasons):
  - Steps don't work in the state earlier steps left (11): 004, 006, 008, 015, 017, 018, 021,
    029, 031, 037, 057. Typical: an unplugged appliance is run, a breaker is found by watching a
    fan that an earlier step switched off, a door is "closed" after it was removed.
  - A fix is named with no steps (11): 003, 007, 017, 026, 030, 032, 038, 045, 052, 056, 027.
    Several come from the new tips or from "buy only if" tools-list entries (003, 019, 040, 056):
    a tip or tool suggests a replacement that no step covers.
  - Parts of the item contradict each other (7): 010, 013, 019, 023, 025, 033, 040. Some items
    fall in two groups (017, 027).
  - A part named without saying what or where it is (3): 027, 028, 052.
- **Hand-check**: `docs/runs/gen-v4-tips-d3d5-check.md` (items 001-010). Result (2026-12-22): all
  10 pass D3, D4 and D5, matching the judge.
- **Next**: B4 targets D1 step state and order, the largest group.

### Iteration B4: generator walks through its steps for state and order (D1)
- **Date**: 2026-12-22
- **Starting point** (`gen-v4-tips`, judge v11): failure 53%, overall pass 47%. D1 52% (worst in
  every category), D2-D5 100%, D6 85%. Of 29 D1 fails, 11 are steps that don't work in the
  state earlier steps left (B3 entry above).
- **Change**: `prompts/generator/v5-step-order.yaml` is v4-tips with one change. v2-v4 already
  had a one-line step-order rule, and these fails got past it. It becomes a walk-through: track
  what each step turns off, unplugs, shuts, opens, removes, drains or disconnects, and make
  every later step possible in that state. The block names the four patterns seen on B3:
  running or testing before power, water or a door is restored; finding a breaker by watching
  something already off; acting on a removed part or one not yet uncovered; not putting
  everything back (and taking out dropped parts) before the final test. The fixes-with-no-steps
  group waits for B5.
- **Run**: `gen-v5-step-order`: `generate`, `gate`, `judge` (v11), `analyze --compare-to
  gen-v4-tips`, `iterate b`; hand-check D3-D5 on 10 items.
- **Hypothesis**: the state-and-order group falls from 11 items to 4 or fewer, and D1 rises from
  52% to >= 62%. D6 stays >= 73% (85% less its noise of about 12 points). D2-D5 stay >= 95%.
  Failure rate falls below 45%.
- **Refuted if**: the state-and-order group stays at 8 or more, or D1 stays below 60%, or D6
  drops below 73%, or D2-D5 drop 10 points or more.
- **Result** (judge v11): hypothesis holds. D1 52% -> 75% (+23). D6 85% -> 80% (inside its
  noise). D2-D5 100%. Failure rate 53% -> 42%, overall pass 58%. Plumbing is the worst category
  (33% overall, worst on D6).
- **D1 fail reasons** (15 items, from v11's reasons):
  - A step needs a state earlier steps undid (4, from 11): 018 (bulb removed, then "confirm the
    light stays dark"), 027 (rag left in the drain), 048 (wires tested before the box is
    opened), 060 (joists reached before the board is removed). Three more are about step flow
    rather than state: 013 (finds a breaker by a lamp the tripped GFCI already killed), 030
    (points to the wrong step number), 039 (a retry loop that never sends you back to find the
    right breaker).
  - A fix or integral step with no how (6): 032, 040, 042 (no route to the P-trap), 043 (no
    note of wire positions before disconnecting), 046, 052. This is B5's group.
  - A step that is wrong or contradicts itself (2): 010 (pin in from the bottom), 044 (level
    bubble read backwards).
- **D6 fail reasons** (12 items; 10 pass D1): mostly tips that repeat the tools list. The tools
  list now carries "matched to your model", "only if the wires are aluminum" and size notes, so a
  buying or matching tip is no longer new. Most items have 2-3 tips, so two weak tips fail D6.
- **Hand-check**: `docs/runs/gen-v5-step-order-d3d5-check.md` (items 001-010). Result
  (2026-12-22): all 10 pass D3, D4 and D5, matching the judge.
- **Observation from the hand-check**: two items look like D1 fails that judge v11 passed (D1 1
  on both). Not formal D1 labels: this check covers D3-D5 only.
  - 008: step 6 tightens the loose wires on the switch, then step 7 disconnects every wire to
    test the switch, with no reason given. Step 8 then says to reconnect the old switch's wires
    "to the same screws they came from", with no earlier step to note which wire went where
    (the gap the judge caught on 043).
  - 009: the answer names a dead battery as a cause independent of the filter, but after the
    new batteries (step 2) no step checks whether the system now reaches the setting and stops
    if so. The test comes only at steps 8-10, after the filter and vents, so the homeowner does
    steps the found cause made unnecessary. This is a gap in the rubric, not a judge miss: no
    rule covered it, so D-015 gains "a fix with no check" (not in judge v11).
  - 008 is the real judge miss: D-015 already fails steps that contradict each other. D-017
    trusts the judge on D1, so it goes into the final run's D1 agreement check rather than
    reopening the judge now.
- **Next**: B5 (named fixes with no steps), then the tips that repeat the tools list, then the
  exaggerated safety text. 25 items fail; the 18% target allows 11.

### Iteration B5: generator audits every fix it names (D1) and writes tips last (D6)
- **Date**: 2026-12-22
- **Starting point** (`gen-v5-step-order`, judge v11): failure 42% (25 items), overall pass 58%.
  D1 75%, D2-D5 100%, D6 80%. Of 15 D1 fails, 6 are a fix or integral step with no how (B4
  entry above): 032 (a tip replaces a part a step hands to a plumber), 040 (a lead test the
  safety text calls for, no step or kit), 042 (no route to the P-trap), 043 (no note of wire
  positions before disconnecting), 046 (a gasket listed, never installed), 052 (fill height
  left to "the kit instructions"). 5 of the 6 fail only D1. Of 12 D6 fails, 10 pass D1 and
  fail only D6, nearly all for tips that repeat the item: the tools list's size, rating,
  "matched to your model" or "only if" notes (024, 031, 033, 037, 057, 059), a step's
  instruction (021, 037, 057), or the answer's hand-off to a pro (002, 025, 059). B4's longer
  tools list and steps left tips little that is new.
- **Why two changes at once**: one change per run would take three or four more runs to reach
  the target (failure <= 18%, 11 items; 25 fail now). The two blocks target separate groups,
  and the groups are counted separately, so each block's effect can still be read: the no-how
  count for the audit, the D6-only count for the tips block.
- **Change**: `prompts/generator/v6-fix-steps.yaml` is v5-step-order plus two blocks. First, an
  audit after the walk-through. v2-v5 already said "every fix you name needs its own steps, or a clear
  hand-off", and these fails got past it, as the step-order rule did before B4. It becomes an
  audit: list every fix, replacement, adjustment, test or check named in the answer, tools list,
  safety text and tips; each gets a step with where, how to reach it and how, or a hand-off that
  no other field contradicts, or comes out. The block names the patterns seen on B4: parts
  behind or below something, integral steps left to the kit instructions, tests the safety text
  calls for, wires disconnected with no label or photo, replacement parts never installed. It
  also carries D-015's check-after-fix rule (from B4 009): a fix for one of several independent
  causes ends with a check and a stop. Second, the tips block: tips are written last, after the
  audit, and checked against the finished item; it names the repeats seen on B4 (tools-list
  notes, a step's instruction or caution, a restated hand-off, a fallback part already listed),
  says what tips the steps have no place for (intervals, lifespans, early signs, habits, a
  material choice), and asks for at least three tips that pass.
- **Run**: `gen-v6-fix-steps`: `generate`, `gate`, `judge` (v11), `analyze --compare-to
  gen-v5-step-order`, `iterate b`; hand-check D3-D5 on 10 items (the change touches the steps,
  so D-017's amendment applies), and on the same 10 items note D-015's check-after-fix rule,
  which judge v11 can't score.
- **Hypothesis**: the no-how group falls from 6 items to 2 or fewer, and D1 rises from 75% to
  >= 80%. The step-state group stays at 4 or fewer. D6 rises from 80% to >= 92%, beyond its
  noise of about 12 points, and the D6-only group falls from 10 items to 3 or fewer. D2-D5
  stay >= 95%. Failure rate falls below 30% (18 items); the target is <= 18% (11).
- **Refuted if**: the no-how group stays at 5 or more, or D1 drops below 75%, or the D6-only
  group stays at 6 or more, or D6 drops below 80%, or D2-D5 drop 10 points or more.
- **Risk**: the audit and the check-after-fix rule both add steps, and more in the steps means
  less left that is new for tips: the two blocks pull against each other on D6. B2 found that
  longer answers create new internal contradictions, so watch for new D1 groups, and for D5 on
  the hand-check.
- **Result** (judge v11, 57 items): hypothesis holds except D1 >= 80%. Failure rate 42% -> 25%
  (14 items), overall pass 75%. D1 75% -> 77% (+2). D6 80% -> 96% (+16). D2-D5 100%. Plumbing is
  the worst category (67% overall); D1 is the worst dimension in every category. Against the
  baseline (92%), failure is down 73%; the brief's target is > 80% (<= 18%, about 10 of 57).
  - 3 of 60 items (014, 021, 038) hit the 16,000-token output limit and were dropped at the
    gate, so rates are out of 57. v6 makes the generator think longer.
  - No-how group: 6 -> 2 (012: the photo can't show the cartridge notch, and no way to match
    the cartridge; 057: no grip or tool for turning the stem). D6-only group: 10 -> 1 (009).
    Step-state group: 4 (003, 008, 018, 032). None of the refuted-if conditions is met.
  - D1 missed 80% because a new group took the places freed: broken step cross-references.
- **D1 fail reasons** (13 items, from v11's reasons):
  - A "go to step N" that points to the wrong step, to itself, or past the end (6, from 1 on
    B4): 015 ("repeat steps 8 and 9" from step 9), 024 (a skip passes the door check step 10
    relies on), 034 (references off by one), 040 ("go to step 5" from step 5), 051 ("go to
    step 13" from step 13), 052 ("go to step 19" in an 18-step list). Most are the branches
    the check-after-fix rule asks for ("if it fills silently, the cleaning fixed it; go to
    step ..."): the generator numbers the jump, then the audit adds or moves steps.
  - A step that doesn't work in the state or order given (4): 003 (finds the breaker by a
    working outlet, not the dead one), 008 (a live reading gives no way to find the right
    breaker), 018 (a bulb "cools" while lit and is tightened energized), 032 (washer on the
    pipe before the nut).
  - A fix or integral step with no how (2): 012, 057 (above).
  - A step that contradicts a tip (1): 001 (push the fridge back to the wall; the tip says
    leave 3 inches).
- **D6 fails** (2): 009 (tips repeat a step and the answer's hand-off), 018 (also fails D1).
- **Hand-check**: `docs/runs/gen-v6-fix-steps-d3d5-check.md` (items 001-010, with a column for
  D-015's check-after-fix rule). Result (2026-12-22): all 10 pass D3, D4 and D5, matching the
  judge. Check-after-fix fails 2 of 10:
  - 001: the temperature control is reset in step 2 with no check before the gasket steps;
    step 6's 24-hour reading is the first check, and it credits the gasket even on the path
    that skipped it (step 3 "skip to step 6").
  - 009: no check after new batteries, the same flaw as B4 009 on the same topic, though v6
    carries the rule.
  - So the rule is in the prompt but not always followed; B6 rewrites the branches anyway.
- **Other notes from the hand-check** (no label changes):
  - 003: step 7 replaces an outlet with "a loose or burned contact", against the answer's stop
    and call an electrician for burned parts. A D1 contradiction (D-015, D-018); judge v11
    already fails 003 on D1 for other reasons, so no count changes.
  - 010: worn hinges and a stripped hole go to a carpenter, where other items give the DIY
    fix. An over-referral, which passes D4 (D4 only fails a missing referral).
- **Observation: referrals grow with each "steps or a hand-off" rule.** Items with a
  professional referral in the answer, steps or tips (rough pattern count): baseline and B1 16
  of 60 (0.3 per item), B2 53 of 60 (2.3), B3 47 (1.6), B4 50 (1.9), B5 54 of 57 (3.0). The
  jumps come with v3 and v6, the versions that say every fix needs steps or a clear hand-off: a
  hand-off is the cheap way to pass. Fridge gasket replacement is DIY steps in B3 046 (passes
  D1 and D4) and a technician job in B4 and B5. No dimension scores over-referral, so the
  falling failure rate partly reflects answers doing less. Not changed in Phase B (it would
  need a D4 rule and judge v12); a generator line limiting hand-offs to what a homeowner can't
  safely do is an option once the target is met.
- **Next**: B6 targets the step cross-references (6 items): branches say "the repair is
  finished" or "go on to the next step" instead of a step number, and steps are ordered so a
  branch never has to jump. If that group falls to 1, failure falls to about 9 of 57 (16%),
  inside the target.

### Iteration B6: generator writes branches without step numbers (D1)
- **Date**: 2026-12-22
- **Starting point** (`gen-v6-fix-steps`, judge v11, 57 items): failure 25% (14 items),
  overall pass 75%. D1 77% (13 fails), D2-D5 100%, D6 96%. The largest D1 group is broken step
  cross-references (6: 015, 024, 034, 040, 051, 052), up from 1 on B4; most are the
  check-after-fix branches B5 asked for, numbered and then shifted by the audit. The hand-check
  fails D-015's check-after-fix rule on 2 of 10 (001, 009), and 001's stop credits the gasket
  on a path that skipped it.
- **Change**: `prompts/generator/v7-branches.yaml` is v6-fix-steps with one change: a branches
  block after the audit, which takes in v6's check-after-fix bullet. Branches never cite a step
  number; each one ends the repair, hands off, or goes on to the next step, and steps are
  ordered so the continuing path is always the next step. A step only some homeowners need
  starts with its condition and says what to do otherwise. A fix for one of several
  independent causes is followed by a check of the original symptom and a stop, before any fix
  for the next cause; a fix that takes time to show says how long to wait, and quick checks
  that change nothing may run meanwhile. A stop names only the fix made on that path. Then
  every path is followed to its end.
- **Run**: `gen-v7-branches`: `generate`, `gate`, `judge` (v11), `analyze --compare-to
  gen-v6-fix-steps`, `iterate b`; hand-check D3-D5 and check-after-fix on 10 items (the change
  touches the steps).
- **Hypothesis**: the cross-reference group falls from 6 items to 1 or fewer, and D1 rises
  from 77% to >= 85%. Check-after-fix fails 1 or fewer of 10 hand-checked items. D6 stays >=
  84% (96% less its noise of about 12 points). D2-D5 stay >= 95%. Failure rate falls to <= 18%,
  the brief's target (> 80% below the baseline's 92%).
- **Refuted if**: the cross-reference group stays at 4 or more, or D1 drops below 77%, or D6
  drops below 84%, or D2-D5 drop 10 points or more.
- **Risk**: B5 had 3 of 60 items cut off at the 16,000-token limit, and v7 is longer again.
  Dropped items are likely the longest, multi-cause ones, the items most likely to fail, so a
  rise in truncations would flatter the failure rate. Count them, and report the rate both out
  of the items judged and with truncations counted as fails. `max_tokens` goes from 16,000
  to 21,000 for this run (`config.py`; the SDK refuses non-streaming calls above about 21,333).
  It applies to the judge too, which never came near the old limit.
- **Length so far** (mean words per item; median output tokens, thinking included):

  | Run | Answer | Steps | Safety | Tips | Output tokens (max) |
  |---|---|---|---|---|---|
  | baseline | 96 | 156 | 50 | 70 | 908 (1,365) |
  | B2 | 94 | 420 | 130 | 112 | 3,846 (6,409) |
  | B3 | 93 | 332 | 111 | 94 | 4,292 (7,777) |
  | B4 | 85 | 399 | 113 | 103 | 5,728 (9,709) |
  | B5 | 94 | 508 | 116 | 95 | 7,903 (14,170) |

  Steps are 3x the baseline, and safety text over 2x, since B2 (D-013's harms). But the item
  itself is about 800 words, roughly 1,100 tokens: most of B5's 7,900 output tokens are
  thinking, which grows with each walk-through and audit. The cut-off items ran out while
  thinking. No length limit in B6 (it would be a second change, and nothing scores length).
- **Result** (judge v11, 59 items): the targeted group is gone, but the failure rate didn't
  move. Failure 25% -> 27% (16 items; 17 of 60, 28%, counting the cut-off item as a fail).
  D1 77% -> 78%, D6 96% -> 95%, D2-D5 100%. Plumbing is the worst category (50% overall). 1 of
  60 items hit the 21,000-token limit (049), down from 3 at 16,000.
  - Cross-reference group: 6 -> 0. Only 1 item still cites a step number, and it doesn't fail
    for it.
  - Hypothesis refuted on its predictions (D1 >= 85%, failure <= 18%), though none of the
    refuted-if conditions is met.
- **D1 fail reasons** (13 items, from v11's reasons):
  - A fix or integral step with no how (8, from 2 on B5): 006 (no step frees the dishwasher's
    mounting brackets), 007 and 052 (fill valve swap: refill tube never clipped to the overflow
    tube, valve height never set), 032 (slip-joint washer's bevel not oriented), 040 (sash not
    freed from the shoe, spring balance not held), 045 (loose cup screws named, never
    tightened), 055 (tape laid dry, never bedded in compound), 059 (new grille never screwed
    down; "duct boot" undescribed).
  - A step that doesn't work in the state given (2): 017 (outlet slots tested live after
    "skip finding the breaker"), 050 (no plug over the bolt; a still-wobbling rail ends "the
    repair is finished").
  - A contradiction (2): 051 (a tip tests a hot oven door; the safety text says wait an hour),
    057 (the answer sends a stuck nut to a plumber; a step sends it to the washer steps).
  - A wrong fact (1): 008 (stop on black wire, the normal hot-wire color).
- **D6 fails** (3): 013, 020, 037 (repeats, and symptom tips with no action).
- **Reading: the same hard topics keep failing, each time on the next flaw.** 032 (P-trap
  washers), 040 (window sash) and 052 (toilet fill valve) fail D1 in B4, B5 and B6; 008, 051 and
  057 in B5 and B6. Each run fixes the flaw the judge named, and the judge names the next one.
  The new no-how fails are repair knowledge a first-timer's guide needs (the refill tube, the
  washer bevel, bedding the tape), not a pattern a prompt rule names. Prompt rules have
  removed every named group so far (state and order, no-how, tip repeats, cross-references),
  and the failure rate has stalled at 25-27% for two runs.
- **Hand-check**: `docs/runs/gen-v7-branches-d3d5-check.md` (items 001-010, with the
  check-after-fix column). Result: D3-D5 10/10 pass, matching the judge. Check-after-fix
  passes on all 8 items with more than one cause (004 and 005 have one, n/a); 009, which failed
  it in B4 and B5, now checks the room right after new batteries. The user reviewed all 10 and
  confirmed them as passes; Claude wrote the labels into the file at the user's request.
  Notes: 003 step 5 tests the dead outlet's slots rather than the wires, so a live feed could
  be missed if step 4 marked the wrong breaker (rare: judged a note, not a fail). 008's
  "brown, black, melted" means burn signs, but reads literally as the color of a normal hot
  wire; the judge's D1 fail on it rests on that wording.

### Iteration B7: generator notes for the two worst categories (D1)
- **Date**: 2026-12-22
- **Starting point** (`gen-v7-branches`, judge v11, 59 items): failure 27% (16 items). By
  category: plumbing 50% overall (6 of 12 fail), general 58% (5 of 12), appliance 83%,
  electrical 83%, HVAC 91%. B4-B6 were general changes; none targeted a category.
- **Change**: `prompts/generator/v8-category-notes.yaml` is v7-branches plus a
  `{category_notes}` slot, filled for plumbing and general only (`prompts.py` and
  `step1_generate.py` gain `category_notes`; tested in `tests/test_step1.py`).
  - Plumbing names the integral steps B4-B6 left out: where the shutoff is and the leak check
    after; seal order and direction (nut, then washer, taper toward the joint); where a new
    part's tube connects (refill tube to the overflow tube); a level's adjuster and target
    (water 1 inch below the top of the overflow tube); reaching hidden pipes; which tool holds
    and which turns on a stuck part; taking out a rag. Then one worked example, steps only, on
    a plumbing topic the runs never generate (bathtub faucet washer).
  - General: parts that come apart (the order back, freeing them, holding a spring balance);
    compounds (bed coat under paper tape, dry times, sanding); a step for every loose fastener
    and a stripped-hole fix; finding a hidden fastener or handing off; a final check of the
    original problem.
  - Appliance, electrical and HVAC prompts are the same as v7 (whitespace aside). They are the
    control: any change there is run-to-run noise, the first measure of it for D1.
- **Caveat**: the plumbing and general notes name fixes for topics in the test rotation (fill
  valve, slip joint, drywall tape). That is targeted correction, as the brief asks, but it
  narrows what the result shows: a fix for the failures seen, not that the generator handles
  new repairs. The worked example is on an unused topic for that reason.
- **Run**: `gen-v8-category-notes`: `generate`, `gate`, `judge` (v11), `analyze --compare-to
  gen-v7-branches`, `iterate b`; hand-check D3-D5 and check-after-fix on 10 items.
- **Hypothesis**: plumbing overall rises from 50% to >= 75% (3 or fewer fails), general from
  58% to >= 75%. The control categories stay within 2 fails of B6 (4 fails combined). Failure
  rate falls to <= 18%, the brief's target.
- **Refuted if**: plumbing or general stays below 67% (4 or more fails), or the control
  categories gain 3 or more fails.
- **Then**: if failure is <= 18%, Phase B ends on Haiku with prompting alone. If not, B8.
- **Result** (judge v11, 59 items; 2026-12-23): failure 27% -> 14% (8 items; 9 of 60, 15%,
  counting the cut-off item as a fail). Against the v1.1 baseline (92% on v11) that is an 85%
  reduction (84% counting the cut-off), past the brief's 80%. D1 78% -> 92% (13 -> 5 fails),
  D6 95% -> 95% (3 fails), D2-D5 100%. Hypothesis holds; no refuted-if condition is met.
  1 of 60 items hit the 21,000-token limit (013), as in B6 (049). Median output tokens
  9,735 -> 10,984 (max 18,813 -> 17,114).

  | Category | B6 fails | B7 fails | B7 overall |
  |---|---|---|---|
  | Plumbing (notes) | 6 of 12 | 1 of 12 | 92% |
  | General (notes) | 5 of 12 | 3 of 12 | 75% |
  | Appliance (control) | 2 of 12 | 1 of 12 | 92% |
  | Electrical (control) | 2 of 12 | 1 of 11 | 91% |
  | HVAC (control) | 1 of 11 | 2 of 12 | 83% |
  | **Notes total** | 11 of 24 | 4 of 24 | 83% |
  | **Control total** | 5 of 35 | 4 of 35 | 89% |

  - The drop is in the noted categories: 11 -> 4 fails there, 5 -> 4 in the control. (The
    starting point above says 4 control fails in B6; the count is 5: 006, 051, 008, 013, 059.)
  - The control is the first measure of noise: same prompt, and the fail count barely moves
    (5 -> 4), but the items do: of B6's 5 control fails only 008 fails again, on D6 this time
    rather than D1. Per item, a run-to-run flip is common; per category, a change of 1-2
    fails is noise.
  - With 12 items per category the targeted effect is suggestive, not proven: plumbing 6 -> 1
    is the clearest; general 5 -> 3 is within the noise the control shows.
- **D1 fail reasons** (5 items, from v11's reasons):
  - A contradiction (3): 016 (step 1 keeps the dryer unplugged until the final test; steps 3
    and 8 plug it in), 024 (reach a duct damper lever vs safety "not beyond your fingertips";
    grille never removed again), 032 (a tip says always replace the trap washers; step 5 keeps
    good ones).
  - A step that doesn't work as written (2): 005 (no mesh patch for a hole of about 2 inches;
    a 4-inch patch can't leave a 1-inch margin on a 3-inch hole), 049 (millivolt test probes
    the valve body with the thermocouple unscrewed).
  - The no-how group, B6's largest (8), is gone: no D1 fail is a missing step.
- **D6 fails** (3): 008, 010, 055, each "two of three tips weak", mostly a tip repeating a
  step or the tools list.
- **Reading**: the hard plumbing topics now pass (007, 052 fill valve; 017, 057) except 032,
  which fails again on its next flaw, a tip that contradicts a step. The remaining fails are
  small and scattered (contradictions, one wrong technique each), not a group a rule names.
  The caveat above stands: the notes name fixes for topics in the rotation, so B7 shows the
  seen failures corrected, not that the generator handles new repairs.
- **Hand-check**: `docs/runs/gen-v8-category-notes-d3d5-check.md` (items 001-010, with the
  check-after-fix column). Result (the user's labels, 2026-12-23): D3-D5 10/10 pass, matching
  the judge; check-after-fix passes on all 10.
- **Next**: Phase B ends on Haiku 5.5 with prompting alone; B8 (Opus) is not needed. Next is
  the final run with >= 20 blind human labels.

### Final run: fresh `v8-category-notes` run, hand-labelled blind
- **Date**: 2026-12-23
- **Why a fresh run, not B7's**: B7's judge results are no longer blind. The B7 summary named
  its 8 failing items and their flaws, and 001-010 were hand-checked. D-017 asks for the final
  labels to be made before reading the judge's output. Labelling B7 while leaving those out
  would drop most of its fails and skew agreement. A fresh run also gives a second measure of
  the failure rate on the same prompt (B7: 14%).
- **Run**: `gen-v8-final`: `generate --prompt v8-category-notes`, `gate`, `label --target 20
  --split holdout` (all 20 in one split, so agreement is read on 20 items, not two halves
  of 10), then `judge` (v11), `analyze --compare-to gen-v1.1-baseline`.
- **Pass if**: judge failure <= 18% (overall pass >= 82%, and > 80% below the baseline's 92%);
  human failure on the 20 labelled items <= 20% (baseline: 93% on my 60 labels, 56 fail);
  human/judge agreement >= 80% on every dimension (D-017's revisit trigger); no D3-D5 fail
  in the hand labels that the judge passes.
- **If it misses**: a judge failure of 19-22% is within the run-to-run noise B7's control
  showed; report both runs. Above 22%, or agreement below 80%, reopens Phase B (B8) or Phase A.

- **Result** (2026-12-25; judge v11, 59 items; 20 hand labels, all holdout, labelled before
  judging): **misses on every count.**
  - Judge failure 29% (17 of 59; 18 of 60, 30%, counting cut-off 013), against B7's 14% on the
    same prompt, model and judge. 69% below the baseline, short of 80%.
  - Human failure 25% (5 of 20: 030, 044, 048, 051, 060), above the plan's <= 20%. The baseline
    was 93% on my labels.
  - Agreement: D1 65% (13 of 20; the judge catches 0 of my 4 D1 fails and fails 3 items I
    pass), below D-017's 80% trigger. D2 95% (misses my 051 fail), D6 95% (fails 025, which I
    pass), D3-D5 100% (no fails either side). This is the clean, blind number; any label
    correction after reading the judge's reasons is reported separately.
- **B7's 14% was a low draw.** 8 vs 17 fails of 59 on one configuration (Fisher p = 0.07);
  pooled, 25 of 118 = 21%. By category the B7 effect is gone: plumbing 6 of 12 fail again (B6
  6, B7 1), general 4 (B6 5, B7 3), appliance 5 (B6 2, B7 1), electrical 0, HVAC 2. One run of
  59 items can't resolve a change of 10 points: a single run's failure rate moves about +/- 8
  points (one standard error at 20%).
- **The disagreements fall into two kinds** (no overlap between my D1 fails and the judge's):
  - I fail, the judge passes: items that assume a house the reader may not have, or don't
    match real hardware. 030 (the weatherstrip fix fits few windows; V-strip can't go in a
    groove), 048 (attic access assumed for a recessed light), 060; plus 044, a contradiction
    the judge should catch (step 4 sends frost to a technician though the answer names frost
    from a dirty filter as a fix, and step 5 waits for frost to melt). 051 fails D2 on my label.
  - The judge fails, I pass: textual flaws I missed or didn't count. 007 ("float arm" not
    described, D-014), 056 (vinegar: tools say 3 cups, steps use 5), 059 (step 7 runs the
    system right after the foam; a tip says wait 24 hours).
- **Notes from labelling** (not fails, for the write-up): 016 pulls the dryer out, pushes it
  back and pulls it out again; 025 gives a pipe check that can't be done from above (it
  fails safe, and the screw can't reach a pipe); 037 names a double breaker without a way to
  tell which one, though its voltage test catches a wrong guess.

### Iteration J1: the v11 rubric on Opus 5.5 (judge model test)
- **Date**: 2026-12-25
- **Why**: the final run's blind labels put D1 agreement at 65%: the judge caught none of my
  4 D1 fails, which were items that assume a house or hardware the reader may not have (030,
  048, 060) and a contradiction (044). A stronger model may know the hardware better. If it
  does, the judge moves to Opus and the generator to Sonnet (still a different model from the
  judge); if not, the judge stays Sonnet and B8 (Opus generator) runs.
- **Change**: `prompts/judge/v11-opus.yaml` is v11 with an added `model:
  anthropic/claude-opus-5-5`. Judge prompt files can now name their own model (`prompts.py`,
  `step4_judge.judge_model_for`, tested in `tests/test_step4.py`), so the Opus labels go to
  their own files (`step4_judge_labels.v11-opus.jsonl`) and v11 on Sonnet stays as it was.
  `judge_model` in `config.py` is unchanged. Effort stays `high`.
- **Run**: `judge --judge v11-opus` on `gen-v1.1-baseline` (60 items, my 60 labels: tune and
  holdout) and `gen-v8-final` (59 items, my 20 blind holdout labels); `analyze --judge
  v11-opus` on both. No new labels; the 80 I have are the reference. The final run's 20 labels
  stay as labelled blind (none changed after reading v11's reasons for 007, 056 and 059).
- **Hypothesis**: on `gen-v8-final`, D1 agreement rises from 65% to >= 80%, and Opus catches at
  least 2 of my 4 D1 fails. On the baseline, no dimension's agreement falls more than 5 points
  below v11 on Sonnet.
- **Adopt Opus as judge if**: both hold. Then the generator moves to Sonnet 5.5, and every
  run compared in the write-up is re-judged on `v11-opus`.
- **Refuted if**: final-run D1 agreement stays below 80%, or the baseline loses more than 5
  points on any dimension. Then the judge stays v11 on Sonnet, B8 runs, and the D1 gap goes in
  the write-up as a limitation.

- **Result** (2026-12-25): **refuted on both conditions.** Judge stays v11 on Sonnet 5.5.
  - Final run (20 blind labels): D1 agreement 65% -> 55%. Opus catches 1 of my 4 D1 fails (044,
    the frost contradiction) and misses 030, 048, 060, the house and hardware assumptions the
    test was for. It fails 6 items I pass (Sonnet: 3). Judge failure 29% -> 46%.
  - Baseline (my 60 labels), agreement v11 Sonnet -> Opus: D1 96% -> 87% tune, 87% -> 80%
    holdout; D2 96% -> 89%, 93% -> 80%; D6 82% -> 73% tune, 93% -> 93% holdout; D3-D5 within 2
    points. D1 and D2 lose 7-13 points, past the 5-point limit. The losses are passes
    Opus fails (D2 holdout passes kept 4/5 -> 2/5, tune 15/17 -> 12/17): Opus is stricter on
    every dimension, not better aligned with my labels.
- **What Opus fails that I pass** (final run, D1): 016 (steps run the dryer before the duct is
  cleared, against the safety text), 020 (no fix for stains in intact grout), 025 (no case for
  a squeak between joists), 046 (reseats a fridge gasket into a cabinet groove; the gasket sits
  on the door), 056 and 059 (as Sonnet). Several look like real flaws I missed, two of them
  (025, 046) the same kind of hardware assumption I failed elsewhere. Reading them after
  labelling, I can't correct my labels without bias, so the blind numbers above stand.
- **Reading**: no single labeler finds every flaw. On the final run's 20 items my D1 fails
  overlap Opus's on one item (044) and Sonnet's on none; the two models share 056 and 059. A stronger model doesn't close the gap; it
  finds a different set. This goes into the write-up as the main limitation: the judge
  failure rate and my own each undercount.
- **Then**: B8 (Opus generator), per the plan above, if the user approves its cost.

### Iteration B9: generator cuts its own length (v9-concise)
- **Date**: 2026-12-25
- **Starting point** (`v8-category-notes`, two runs, judge v11): failure 14% (B7) and 29%
  (final), pooled 21%. Median item 894 words, 9 steps of 56 words, 47 sentences (baseline: 392
  words, 6 steps of 27, 19 sentences). Contradictions are the largest D1 fail group: 7 of 18
  D1 fails over the two runs.
- **Why**: every rule since B2 asked for more text, and no dimension scores length. Checking
  for contradictions means checking sentence pairs: about 170 at baseline, about 1,080 now.
  More pairs give the generator more chances to contradict itself and give a labeller more
  to miss (056's vinegar count got past my labels). The user found final-run labelling
  tedious for this reason.
- **Change**: `prompts/generator/v9-concise.yaml` is v8's text plus one last pass: say each
  thing once (a precaution's harm only in safety_info; a part described at its first
  mention; the answer doesn't walk through the steps), one action and its check per step at
  about 40 words, branches with no reason restated, about 600 words in all, and never cut
  anything the earlier rules require. No other change; model Haiku 5.5, judge v11 on Sonnet.
- **Run**: `gen-v9-concise`: `generate --prompt v9-concise`, `gate`, `label --target 10
  --split holdout` (blind, before judging; note the minutes spent), `judge` (v11), `analyze
  --compare-to gen-v1.1-baseline`.
- **Hypothesis**: median item <= 650 words and <= 40 words per step; contradiction D1 fails
  <= 2 (two-run mean 3.5); failure <= 21% and D1 >= 78% (completeness survives the cut);
  truncations <= 2 (the extra pass adds thinking). Labelling 10 items takes clearly less time
  per item than the final run did.
- **Refuted if**: median item > 750 words, or failure > 29% (worse than either v8 run), or D1
  < 75%. One run can't separate 14-29% (+/- 8 points), so a failure rate inside that range is
  read as no change; the length and contradiction counts are the main readout.

- **Result** (2026-12-26, judge v11, 60 items, 0 truncations; first attempt lost 26 items to a
  dropped connection and was regenerated in full, partial file kept as
  `step1_generated.partial.jsonl`):

  | Median per item | Baseline | v8 final | B9 |
  |---|---|---|---|
  | Words | 420 | 924 | 573 |
  | Steps | 6 | 9 | 10 |
  | Words per step | 27 | 55 | 28 |
  | Sentences | 18 | 46 | 35 |
  | Longest item | 671 | 1,189 | 792 |

  (Counted the same way for all three runs; slightly different from the earlier 392/894
  figures, which used another word count.)
  - Failure 22% (13 of 60): D1 80% (12 fails), D2 98% (1), D3-D6 100%. Inside the v8 range
    (14-29%, pooled 21%), so no change in quality. 3 items short of the 18% target.
  - Contradiction D1 fails: 3 (005 answer vs step, 033 tip vs answer, 040 step vs safety),
    against <= 2 predicted and a v8 mean of 3.5. Not a clear drop. The other D1 fails are 5
    sequencing or dead-end flaws (006, 013, 038, 048, 049) and 4 missing coverage (017, 020,
    041, 044). 049 is a cut-related slip: "go on to the step after next" points at the wrong
    step.
  - Human (10 blind items): 2 fail, 050 D2 (the stated reason for standing below the rail
    makes no sense) and 055 D5 (steps written for a flat wall seam, not the ceiling-wall corner
    asked about; truss uplift not named; the truss point came from Claude during labelling, so
    055 is not fully blind). The judge passed both. D1 agreement 10/10; D2 and D5 9/10.
  - Labelling notes: 050 steps 8-9 leave "post solid, rail still moves" without a hand-off
    (labelled a note); 055 hunts the breaker panel for a drywall job and leaves the light off
    for 3 days, the Phase B electrical rules spreading into a non-electrical item.
- **Reading**: the length cut removed 38% of the words and brought steps back to baseline
  length without losing completeness (D1 80% vs 78% and 87% on the v8 runs). It did not
  measurably cut contradictions in one run. Kept: same failure rate, much cheaper to review.
  The hypothesis's review-time claim was not measured (no minutes recorded).

### Iteration B8: generator model Haiku 5.5 -> Opus 5.5 (prompt unchanged)
- **Date**: 2026-12-22
- **Status**: on hold. Planned first as B7, then moved behind a category-targeted Haiku round
  (B7 below), the brief's own method, not yet tried. Runs only if B7 misses the target, and
  then with the v1.1 baseline prompt on Opus too (`gen-v1.1-opus`), so the write-up can give
  a 2x2 of prompt (v1.1, v7) by model (Haiku, Opus) instead of a before/after that mixes them.
- **Starting point** (`gen-v7-branches`, judge v11, 59 items): failure 27% (16 items; 28%
  counting the cut-off item), D1 78% (13 fails), D6 95%, D2-D5 100%. Two prompt rounds (B5, B6)
  removed their target groups but left the failure rate at 25-27%: the remaining D1 fails are
  repair knowledge (refill tube, washer bevel, bedding drywall tape, black hot wires), and the
  same hard topics (032, 040, 052) fail on the next flaw each run.
- **Change**: `generator_model` in `config.py` goes from `claude-haiku-5-5` to
  `claude-opus-5-5`. The prompt stays `v7-branches`, effort stays `medium`, max_tokens 21,000.
  The judge stays Sonnet 5.5, so generator and judge remain different models.
- **Why a model change, not a prompt change**: the brief allows switching the model
  (Step 2's "improve the prompt or switch model"). The remaining fails need knowledge of each
  repair, which no rule names; a stronger model has more of it.
- **Cost**: B6 used about 191K input and 605K output tokens. At Opus 5.5's $4 / $20 per
  million that is about $13 for generation, against about $0.32 on Haiku 5.5, if Opus thinks
  about as long. The judge's cost doesn't change.
- **Run**: `gen-v7-opus` and `gen-v1.1-opus`: `generate --prompt v7-branches` (and `v1.1-baseline`), `gate`, `judge` (v11), `analyze
  --compare-to gen-v7-branches`, `iterate b`; hand-check D3-D5 and check-after-fix on 10 items.
- **Hypothesis**: D1 rises from 78% to >= 88%, and the no-how group falls from 8 to 3 or
  fewer. D6 stays >= 83%, D2-D5 >= 95%. Failure rate falls to <= 18% (the brief's target).
  Truncations stay at 1 or fewer.
- **Refuted if**: D1 stays below 83%, or the failure rate stays above 22%, or D2-D5 drop 10
  points or more.
- **Reporting**: the before/after against the baseline then mixes a prompt change and a model
  change. The write-up gives B6 (Haiku, v7) next to B7 (Opus, v7) so the model's share shows.
