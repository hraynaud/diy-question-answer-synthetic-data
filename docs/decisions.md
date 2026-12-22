# Decisions

Why the gate's rules, lists and thresholds are what they are. One entry per decision, newest
last. Add or update an entry in the same commit as the code change it explains.

Status: **in code** (implemented), **planned** (decided, not yet implemented), **superseded**
(replaced by a later entry; link to it).

<!-- Template:

## D-NNN: [Short title]
- **Date**: YYYY-MM-DD
- **Status**: in code / planned / superseded by D-NNN
- **Rule**: the check key(s) affected
- **Decision**:
- **Evidence**:
- **Revisit if**:
-->

## D-001: Length thresholds come from the generated data, not the benchmark
- **Date**: 2026-12-08
- **Status**: in code
- **Rule**: `d1_answer_length`, `d5_question_length`, `d6_tip_length`
- **Decision**: `MIN_ANSWER_LEN = 100`, `MIN_QUESTION_LEN = 40`, `MIN_TIP_LEN = 40`. Each sits
  below the shortest acceptable text, so it only catches broken output.
- **Evidence**: First thresholds (1000 / 600 / 60) passed 0 of 5,000 benchmark items and 0 of 60
  generated items. Lengths (min / median): questions benchmark 45 / 87, generated 58 / 134;
  answers benchmark 686 / 989, generated 147 / 391; tips benchmark 66 / 112, generated 56 / 98.
  The 10 shortest questions and tips in the baseline are all acceptable
  (`archive/shortest-fields-review.md`).
- **Revisit if**: a new run produces truncated or fragment text that passes.

## D-002: One-sentence answers are left for labelling, not the gate
- **Date**: 2026-12-08
- **Status**: in code
- **Rule**: `d1_answer_length`
- **Decision**: Keep `MIN_ANSWER_LEN` at 100, so the three 147–154 char one-sentence drywall
  answers pass the gate and are labelled as D1 failures.
- **Evidence**: The brief's D1 says the `answer` must contain enough detail to finish the repair;
  these don't. The gate should stay lenient so the baseline's real failures are measured.
- **Revisit if**: labelling shows short answers are a large share of D1 failures and a cheap rule
  would catch them reliably.

## D-003: Safety length minimum is 80 characters
- **Date**: 2026-12-08
- **Status**: in code
- **Rule**: `d2_safety_length`
- **Decision**: `MIN_SAFETY_LEN = 80`, as the brief sets.
- **Evidence**: The exercise "specific safety text of 79 characters fails" requires it. Nothing in
  either set is under 80 (benchmark min 88, generated min 119), so it rejects nothing.
- **Revisit if**: never, unless the brief changes.

## D-004: Generic safety phrases are removed and the remaining length is checked
- **Date**: 2026-12-08
- **Status**: in code (replaced `generic_safety_info_absent`)
- **Rule**: `d2_generic_phrase`
- **Decision**: Keep "be careful", "use caution", "stay safe", "be safe" in `GENERIC_SAFETY`, but
  don't reject on a match. Remove those phrases from `safety_info` and pass if at least
  `MIN_SAFETY_LEN` characters remain (`specific_safety_length`).
- **Evidence**: Rejecting on any match failed 353 of 5,000 benchmark items and 8 of 60 generated,
  all with specific content ("use caution when pouring boiling water — pour slowly…", "be careful
  with sharp metal fins on the condenser…"). The exercises still need "Be careful." and the
  "Stay safe and use caution around the wiring…" text to fail; both leave less than 80 chars.
  Result (2026-12-08): exercises 7 of 7; rejects 0 of 5,000 benchmark and 0 of 60 generated.
- **Revisit if**: a generic text with lots of filler passes the gate.

## D-005: "avoid", "watch for", "be cautious", "be ready" are not block-listed
- **Date**: 2026-12-08
- **Status**: in code
- **Rule**: `d2_generic_phrase`
- **Decision**: Leave these off `GENERIC_SAFETY`.
- **Evidence**: They're verbs whose object decides vagueness. Every occurrence in the baseline names
  a specific hazard ("avoid touching exposed wiring", "be ready for residual water and sludge in
  the trap"). The benchmark has about 530 "avoid…" and 75 "be cautious…" uses, all specific.
  "watch out" and "keep an eye" don't appear in `safety_info` at all.
- **Revisit if**: a run shows a stand-alone vague form ("avoid injury", "watch out").

## D-006: D4 triggers are specific phrases; escalation is multi-word
- **Date**: 2026-12-08
- **Status**: in code
- **Rule**: `d4_escalation`
- **Decision**: Triggers: "gas line", "main panel", "electrical service panel", "main service
  panel", "external meter". Escalation: "licensed plumber", "licensed electrician", "call a
  professional", "permit", "electrical inspection", "licensed hvac technician", "licensed
  technician", "hvac technician" (lists as of the 2026-12-09 update below). Rule: fail only when a trigger appears and no escalation does
  (`missing_escalation = needs_pro and not points_to_pro`).
- **Evidence**: "main/service panel" (from the workbook) never matches real text. "sump pump" is
  ordinary DIY. Bare "professional" matched "professional-grade" and "a professional result" (829
  benchmark answers mention a pro, many not as escalation); "inspection" matches "visual
  inspection". An answer that mentions a pro without a trigger passes: the benchmark's
  "stop and call a licensed electrician if you find aluminum wiring" is good practice, not a
  failure.
- **Update 2026-12-09** (run `gen-v1.1-baseline`): the rule fired for the first time and wrongly
  dropped `gen-v1.1-baseline-019` (furnace not igniting). The trigger "service panel" matched the
  furnace's "service panel door", and the answer's escalation, "call a licensed HVAC technician",
  wasn't in the list. Triggers "service panel" → "electrical service panel", "main service panel";
  escalation adds "licensed hvac technician", "licensed technician", "hvac technician". After the
  change: 60 of 60 pass; 0 benchmark rejections; exercises and hand-built cases still pass. No
  answer in this run now contains a trigger.
- **Revisit if**: a run contains hazardous work (gas, panel, refrigerant), or a topic brings a new
  kind of pro (gas utility, appliance technician).

## D-007: D4 is tested with hand-built cases, not generated data
- **Date**: 2026-12-08
- **Status**: in code (`MY_PRECHECK_CASES` in the notebook, 4 of 4 pass; move to
  `tests/test_owner.py` with `owner.py`)
- **Rule**: `d4_escalation`
- **Decision**: Test the rule with three hand-built items: trigger without escalation fails;
  trigger with escalation passes; no trigger passes. Don't change the baseline prompt to produce
  hazardous items.
- **Evidence**: No trigger appears in any baseline or benchmark answer, so `d4_escalation` passes
  everything without being exercised. A 0 rejection count doesn't show the rule works.
- **Revisit if**: Phase A (judge calibration) needs D4 failures to measure agreement; then
  consider a small separate probe set, labelled and judged as its own segment.

## D-008: Regenerate the baseline with a per-item repair topic
- **Date**: 2026-12-09
- **Status**: in code; run `gen-v1.1-baseline` generated and passed the gate (60 of 60, 0 duplicates)
- **Rule**: Step 1 generation; Step 2 dedup and category balance
- **Decision**: New prompt version `prompts/generator/v1.1-baseline.yaml`: the v1 prompt plus one
  line, "The problem: {topic}." Topics rotate within each category through `CATEGORY_TOPICS`
  (`src/diyqa/step1_generate.py`), which lists the benchmark's own `equipment_problem` values (12
  electrical, 27 appliance, 15 plumbing, 14 hvac, 19 general). Each record logs its `topic`.
  Regenerate 60 items as run `gen-v1.1-baseline`; `baseline` stays as the record of the failure.
  Still no per-dimension guidance, so the baseline stays plain.
- **Evidence**: The `baseline` run failed the gate: 48 of 60 passed (needs 50), 12 word-for-word
  duplicates, electrical 3 of 48 (6%, needs 20%). 8 electrical items were the same GFCI question.
  Topping up electrical with v1 (the cheaper option) would mostly produce the same question again.
  The brief allows this fix: "if ... a category is under-represented, improve the prompt or switch
  model and regenerate Step 1" (`project-description.md:34`). Topics also fix the near-duplicates
  text dedup can't catch (`general` was mostly drywall holes).
- **Trade-off**: The baseline now covers the benchmark's repairs instead of whatever the model
  picks. Topics are not only about the set (duplicates, balance): they likely change individual
  items too. D5 may improve (a concrete problem to answer), D4 gets new chances to fail (topics
  such as "Furnace not igniting", "Gas oven igniter clicking", "Water heater not producing hot
  water"), and the list sets the difficulty. So v1.1 results are not comparable with v1. That's
  acceptable: v1 never passed the gate, so there is no v1 baseline to protect, and every corrected
  prompt (v2+) keeps `{topic}` with the same rotation, so each corrected item answers the same
  problem as the baseline item in the same position and the before/after comparison measures only
  the correction.
- **Why v1.1, not v2**: the version number marks the prompt's role, not the size of the change
  (D-009). v1.1 is still a baseline with no per-dimension guidance; v2 is reserved for the first
  correction.
- **Revisit if**: `gen-v1.1-baseline` still has duplicates or fails the gate (then v1.2, D-009), or its
  baseline failure rate is under 15% (D-011).
- **Follow-up**: Re-check D-001 to D-007 against the new run (lengths, block-list rejections).

## D-009: Prompt versions and runs
- **Date**: 2026-12-09
- **Status**: in effect (a convention; nothing in code enforces it)
- **Rule**: generator prompt versions, run names
- **Decision**:
  - **v1, v1.1, v1.2…** are baseline prompts: no per-dimension guidance. A new v1.x only fixes what
    the gate rejected (duplicates, category balance, broken output). **The baseline is the first
    v1.x whose run passes the gate.** If v1.1 fails, v1.2 is written to fix that gate failure and
    becomes the baseline if it passes.
  - **v2, v3…** are corrections in Step 6 Phase B, written after the baseline has been labelled and
    judged. Each must also pass the gate before it is labelled or judged.
  - **One prompt version per run, and a new run name for each new prompt.** The setup cell
    derives the run name from the prompt: `RUN = f"gen-{GEN_PROMPT}"` (so v1.1 runs as
    `gen-v1.1-baseline`), and changing `GEN_PROMPT` gives a new run folder. The generation cell
    also skips a run that already has items; calling `generate` directly does not. The old v1 run
    keeps its earlier name, `baseline`.
  - **Prompt files are never edited after they've run**, and no run is deleted. A failed or
    reverted version keeps its file, run folder and notes as the record of why the next version
    exists. "Revert" (iteration log) means the next version starts from the last kept prompt, not
    that anything is undone.
  - Each run gets `docs/runs/<run>.md`, whose header names its prompt version.
- **Evidence**: `baseline` (v1) failed the gate and was replaced by v1.1 (D-008). The brief: "do
  not pass a weak batch to Steps 3–4" (`project-description.md:242`); the iteration log is a
  deliverable, so abandoned versions are part of the record.
- **Revisit if**: the CLI replaces the notebook (default `--run` from `--prompt`).

## D-010: Topics are used in a fixed order, not at random
- **Date**: 2026-12-09
- **Status**: in code
- **Rule**: `generate` topic selection
- **Decision**: Each category's topics are used in list order; a category's k-th item gets topic k
  (wrapping when a category has more items than topics). The rotation continues across top-ups
  because it counts the category's records already in the run.
- **Evidence**: Reproducible; every topic is used once before any repeats (random picks would
  repeat some and skip others); corrected runs get the same topic in the same position as the
  baseline, so differences come from the prompt.
- **Known effects**: In a 60-item run only the first 12 topics per category are used: appliance
  skips 15 of 27, general 7 of 19, plumbing 3, hvac 2. The list order (a mix of appliances first)
  was chosen when the lists were copied in, not taken from the benchmark. A failed generation still uses up its topic, so a category can
  end up with 11 distinct repairs; a top-up of 1 brings the topic back after the list wraps.
- **Revisit if**: you want chance to choose which topics are used: shuffle each list once with a
  fixed seed (`random.Random(42).shuffle(...)`), which keeps runs reproducible.

## D-011: Targets for gate pass and baseline failure rate
- **Date**: 2026-12-09
- **Status**: in effect (from the brief)
- **Rule**: Step 2 gate; Steps 3-5 metrics
- **Decision**:
  - **Gate**: at least 50 items pass (`project-description.md:303`; 83% of 60) and every category
    is at least 18% of what passes (the brief's 20% minus its tolerance; see below).
    Expect almost every item to pass: the gate drops only clearly broken items. Many drops mean the
    generator produces broken output or the precheck is too strict.
  - **Failure rate** = share of gated items failing at least one dimension (`overall_pass =
    false`), computed separately from human labels (20+ items, `:305`) and judge labels (every
    item). The baseline needs at least 15% (`:123`); the corrected run needs at most 20% of the
    baseline's, for both human and judge labels (`:124`, `:133`). It is not the gate pass rate and
    not agreement.
  - **Agreement** = per dimension, share of items where human and judge give the same verdict.
    Phase A needs at least 80% on every dimension before the judge's failure rate is trusted.
    With 20 human labels each item is 5 points, so at most 4 disagreements per dimension.
  - **If the baseline fails less than 15%**: first re-read passing items against the rubric's
    strict wording (D2 needs the precaution as well as the hazard; D1 needs an answer the repair
    can be finished from). If the labels hold, ask the course (instructor, TA or forum) with the
    evidence, record the answer here, and don't make the prompt worse to reach 15%. With no answer
    before the deadline, decide and state it in the write-up.
- **Category threshold: 18%** (decided 2026-12-09). The gate applies `min_share = 0.18`; the
  brief says each category must be at least 20% "within a small tolerance" (`:34`), and 18% is
  that tolerance. With 12 per category every category starts at exactly 20%, so 18% lets one
  dropped item in a category through instead of failing the whole run.


## D-012: D1 fails when a step relies on a part named only by its technical term
- **Date**: 2026-12-09
- **Status**: in code (`prompts/judge/v1.yaml`, D1); applies to human labels too
- **Rule**: D1 answer_completeness (labelling and judge)
- **Decision**: D1 also fails if a step requires the homeowner to find, test or handle a part that
  is named only by its technical term, with no description of what it is, where it is, or what it
  does. Terms that only name a possible cause the homeowner isn't asked to act on don't count.
  Pass: "inspect the flame sensor, a thin metal rod near the burners". Fail: "look at the inducer
  motor and pressure switch tubing for blockages" (both from `gen-v1.1-baseline-019`).
- **Evidence**: The brief's D1 asks whether a homeowner could "actually complete the repair"
  (`project-description.md:93`). A homeowner who can't identify the part can't do the step. The
  v1.1 topics (furnaces, gas ovens, dryers) bring more parts like solenoids and inducers.
- **Why D1**: D4 is about whether the job suits a homeowner, not how it's explained; D6 covers
  tips only; D5 (context) is close, but one flaw should count against one dimension.
- **How it's applied**: the judge prompt is the single source of the rubric. Judge v1 hadn't run,
  so v1 was edited in place; later rubric changes go into a new judge version (v2, v3...). Human
  labelling uses the same wording; the notebook's labelling table (section 3) is a short summary
  of it.
- **Revisit if**: Phase A shows human/judge disagreement on D1 concentrated on items with technical
  terms (then add examples or tighten the wording in a new judge version).

## D-013: D2 needs a stated hazard, not only a precaution
- **Date**: 2026-12-10
- **Status**: in code (`prompts/judge/v1.yaml`, D2); applies to human labels too
- **Rule**: D2 safety_specificity (labelling and judge)
- **Decision**: D2 passes only if `safety_info` states both what can go wrong (injury or property
  damage) and what to do about it. Fails: a precaution with no stated hazard ("Shut off the water
  supply before disassembling anything"), and technique advice with no hazard ("Lay a towel under
  the trap"). Passes: "Shut off the water supply to avoid flooding when you open the line".
  Property damage beyond the repair (flooding, water damage) counts as a hazard. Obvious hazards still need
  stating, but a few words are enough: "Turn off the breaker so you can't get a shock" passes;
  no explanation of why the hazard is dangerous is needed (clarified 2026-12-15). One stated
  hazard with its precaution is enough: other precautions in the same text may leave their hazard
  implied, and the stated hazard need not be the main one for the repair (clarified 2026-12-15,
  from item 060: dust hazard stated, wiring and structural hazards implied, passes).
  Two things don't count as the stated hazard (clarified 2026-12-15, from the D2 re-check):
  damage to the part being worked on from poor technique ("Avoid over-tightening nuts, which can
  crack plastic components") is a tip, not safety (items 012, 027, 047); and hitting something is
  not the hazard, its consequence is: "avoid drilling into wiring or plumbing" fails, "...so you
  don't get a shock or burst a pipe" passes (item 050).
  Two more limits on the stated hazard (clarified 2026-12-18, from the fresh holdout):
  - **State the harm, not only the substance or condition**: "the dust contains crystalline
    silica" names a substance and fails; "sawdust can irritate the lungs and eyes" names the harm
    and passes (item 020 fails).
  - **Name the harm in plain words** (clarified 2026-12-19, replaces the 2026-12-18 call on 041
    and the 2026-12-16 call on 006): the stated hazard must use a harm word: shock or
    electrocution, fire, explosion, burns, toxic fumes or poisoning, cuts, a fall, a back
    injury, flooding or water damage. A category, property or condition doesn't count, however
    obvious: "avoid electrical hazards" (006, 046), "lint is highly flammable" (041), "keep
    flammable materials away" (049), "never mix bleach with ammonia" (035) and "don't work with
    wet hands" (018) all fail. Why: these gray areas are easy for a person and drift for a
    model; one literal test is the only one both can apply the same way, and it's also what
    Phase B should push the generator to write. Re-checked 2026-12-19: damage to the part
    being repaired stays excluded (004, 035, 052 fail); a specific precaution with a named harm
    passes even if it opens with "be careful" ("be careful with screwdrivers near the door edges
    to avoid pinching fingers", 046).
  - **The hazard must be one the steps create**: a precaution for something the repair never does
    doesn't count. "Lift heavy parts with a helper to avoid back injury" when no step lifts
    anything heavy fails; the levelling step that tilts the machine is the real lifting risk and
    gets no precaution (item 011 fails). Same idea as D-016's unrelated-maintenance tip.
  - **"De-energized" is not a harm**: "verify the wires are de-energized" never says shock
    (item 038 fails).
- **Evidence**: Found while labelling `gen-v1.1-baseline` (23 items labelled): some `safety_info`
  reads like a tip, and some gives a precaution with the hazard left implied. The brief's D2 asks
  for the specific hazard and the specific precaution (`project-description.md:94`).
- **Why literal**: "an obvious hazard counts" is a judgement call that drifts, for the labeller and
  the judge; Phase A needs ≥ 80% agreement on D2. Safety text that says why is also more useful,
  so the failure is fair. It also gives Phase B a clear target.
- **Alternatives considered**: pass when the hazard is obvious from the precaution (rejected:
  inconsistent); count only injury as a hazard (rejected: flooding and damage are real DIY risks
  and the brief doesn't limit D2 to injury).
- **How it's applied**: judge v1 still hadn't run, so v1 was edited in place (as in D-012). The 23
  labels made before this rule were re-checked on D2 with `review_dim`.
- **Revisit if**: D2 failures dominate the baseline because of this rule alone, or Phase A shows
  disagreement on implied-hazard cases.

## D-014: Where D-012's "technical term" line falls
- **Date**: 2026-12-14
- **Status**: decided for human labels. Not yet in the judge prompt (see "How it's applied")
- **Rule**: D1 answer_completeness (labelling and judge); sharpens D-012
- **Decision**: A part counts as "named only by its technical term" under D-012 if its name
  rarely comes up in everyday conversation, books, TV or film. Such a part needs a description
  of what it is, where it is, or what it does, or D1 fails. A part whose name people meet in
  daily life needs none.
  - **Obvious, no description needed**: light switch, breaker, filter, drain hose, hinge screws,
    faucet handle, joists, downrod (a ceiling fan's downrod is clear from context).
  - **Needs a description**: closet flange, bonnet nut, valve seat, impeller, sump, newel post,
    stair stringer, flapper, fill valve, float, cartridge, baluster, canopy (ceiling fan),
    set screws.
  - **The AC disconnect** (outdoor shutoff for the condenser) needs where it is relative to the
    AC unit and what it looks like. "Disconnect" as a verb ("disconnect the wires") is not a part.
  - **A part the question already locates** needs no description: the homeowner who reports a
    broken pull chain knows where the pull-chain switch is, since it's what the chain was
    attached to (058, holdout, passes; clarified 2026-12-16). Not carried into the judge prompt,
    because it came from a holdout item. A stricter generator prompt could still ask for it
    (Phase B).
  - A part not listed here: apply the test, and add it to one of these lists.
- **Evidence**: Judge v1 failed D1 on 14 items I passed; several name parts like these with no
  description (027 "closet flange", 047 "bonnet nut", 012 "valve seat", 050 "newel post",
  006 "impeller"). Re-reading 027: the step says to inspect the flange, with no word on what or
  where it is. That fails D-012 as written; my label was more lenient than my own rule. This is
  D-012's "Revisit if" case (`docs/runs/judge-v1-d1-disagreements.md`).
- **Why everyday language as the test**: it can be checked without knowing the repair, and it
  doesn't depend on how handy the homeowner is. Words like "float" and "cartridge" are common,
  but not as names of a toilet or faucet part, so they fail.
- **Why a test, not item-by-item calls**: deciding each disputed item while knowing the judge's
  verdict drifts the labels toward the judge. A stated test, applied to every labelled item,
  keeps the labels mine.
- **Alternatives considered**: keep passing parts a "handy" homeowner would know (rejected: that
  is the lenient reading that disagreed with D-012's own examples); fail every technical term
  (rejected: light switch and breaker are technical but obvious).
- **How it's applied**: re-check D1 on all 30 labelled items with `review_dim` (it shows my
  current label, not the judge's), then re-run `analyze` for v1 and v2 on the corrected labels.
  This is a label correction, not a judge iteration. If D1 agreement is still under 80%, the
  test and the examples above go into the next judge version as rubric lines.
- **Revisit if**: the test splits similar parts inconsistently, or the judge's reasons (once it
  reports them) show it draws the line elsewhere.

## D-015: D1 steps must work as written, fix every named cause, and leave out nothing integral
- **Date**: 2026-12-15
- **Status**: decided for human labels. Not yet in the judge prompt
- **Rule**: D1 answer_completeness (labelling and judge); adds to D-012 and D-014
- **Decision**: D1 fails if any of these holds.
  - **The steps don't work in order**: they contradict each other, the tools list or the
    safety text (added 2026-12-20, D-018: a step that repairs scorched wiring the safety text
    says to leave to an electrician; baseline 003, 033, 048, B1 003), a step
    can't be done in the state an earlier step left (001: power cut in step 1, step 4 needs the
    fan and compressor running, power back only in step 6), or a step makes the problem worse
    (015: the shim pushes the door further into the rub).
  - **A named cause or defect has no fix**: every cause the answer identifies needs a fully
    defined fix. Sending that cause to a professional, with the point to stop at, counts as its
    fix (051: the bent hinge is covered by the tip "if the door still will not close flush after
    tightening the hinges, the hinge assembly or springs may need professional replacement",
    passes). An action the problem itself makes obvious needs no detail (051: "realign the door"
    when the door won't close).
  - **A step integral to the repair is missing**: if a part must be undone for the repair, the
    steps say so. Exception: a step that is both simple and unavoidable while doing the named
    action counts as obvious (008: unscrewing the ground wire to remove a switch, passes). A step
    that isn't simple still needs saying where and how ("remove the inducer housing" with no
    location or method fails). Obvious housekeeping is not required either ("set the screw
    aside", which glove goes on first).
  - **Rewiring a replacement**: "note the wire positions" or "take a photo of the wiring" before
    disconnecting is enough to rewire the new part, unless the problem is that the wiring was
    wrong to begin with; then the correct wiring must be given.
  - **Same circuit** (added 2026-12-17): a step that asks the homeowner to check or reset
    outlets "on the same circuit" or "downstream" of a GFCI must say how to tell which ones they
    are (e.g. switch off the breaker and see which outlets go dead, or look for a "GFCI
    protected" sticker). A first-timer can't see how a house is wired, so without that the step
    can't be done. Fails: 008 ("confirm ... other outlets on the same circuit have power"), 013
    (already failed), 003 ("press RESET on any GFCI outlet on the same circuit", unlabelled).
    A tip that only describes a symptom ("if other lights on the same circuit flicker, call an
    electrician", 033) asks for no check and is judged as usual.
  - **Optional steps** (added 2026-12-17): an optional step gets no exemption. If the answer
    offers it, it must be doable as written; "if you are comfortable doing so; otherwise, skip
    this step" doesn't excuse a missing where or how, because a first-timer can't judge their
    comfort with something never explained. A step that is doable as written may be skipped
    if the rest still gives a fix or a clear point to call a pro. Fails: 034 step 5 ("confirm
    the thermostat's wiring has power at the furnace control terminals"): the terminals are
    undescribed (D-014), and the only tester listed is a non-contact voltage tester, which
    usually can't detect 24 V thermostat wiring, so the step contradicts the tools list.
  - **A fix with no check** (added 2026-12-22): when the answer names causes that can each
    explain the problem alone, the steps that fix one of them must end with a check of whether
    the problem is gone, and say to stop there if it is. Without that check, the homeowner does
    steps the found cause made unnecessary and can't tell which fix worked. Fails: B4 009 (new
    batteries in step 2, no check until steps 8-10, after the filter and vents). Passes: B4 008
    steps 1-3 (each ends "if the light works, the repair is finished"). Not in judge v11.
  - **The whole item counts**: assume the homeowner reads everything, tips included, before
    starting. An instruction the repair needs counts wherever it appears (043: the photo-the-
    wiring tip supplies the rewiring step, passes). Weak tips or safety text don't fail D1 on
    their own; they're scored by D6 and D2.
- **Evidence**: judge v3's D1 reasons on 008, 015, 043, 051, and my own fail on 001, which judge
  v3 passed. Re-check outcome: 001 and 015 fail; 008, 043 and 051 pass (all three borderline).
- **Why**: "enough detail to complete the repair end to end" didn't say what counts as missing;
  these are the cases where my labels and the judge split.
- **How it's applied**: re-check D1 on all 30 labelled items with `review_dim`, then re-run
  `analyze`. This is a label correction; the rule goes into judge v4's D1 rubric.
- **Revisit if**: "integral" vs "obvious" splits similar steps inconsistently.

## D-016: Most tips must help a first-time homeowner
- **Date**: 2026-12-16
- **Status**: decided for human labels. Not yet in the judge prompt
- **Rule**: D6 tip_usefulness (labelling and judge)
- **Decision**: D6 passes if **more than half** of the tips are useful: something a homeowner
  with no repair experience might not think of, and that improves the outcome, avoids a mistake,
  or avoids expense. With 3 or 4 tips that means at most one weak tip. (Changed 2026-12-16 from
  "every tip; one weak tip fails": reading judge v5's reasons showed most items mix one weak tip
  with useful ones, and failing the whole item for one weak tip hid the useful advice.) A tip can pass even when the repair would technically succeed
  without it, if it prevents an unhappy outcome.
  - **Passes**: "put a towel over the drain" (a first-timer doesn't think of it until a part is
    lost); "wrap the shower head in a rag before using the wrench" (protects the finish; the
    repair would work without it, but the homeowner ends up with a scratched fixture).
  - **Fails**: a tip that restates a step (it adds nothing the homeowner doesn't already have),
    and generic advice not specific to the repair.
  - **Maintenance tips** pass only if they keep this problem from coming back: tied to the cause
    the answer identified, and something a first-timer might not know ("use a drain screen and
    clear it weekly" after clearing a hair clog). General upkeep unrelated to this problem fails
    ("flush the tank once a year" on a pilot-light repair), and so does a generic reminder even
    when it is related ("replace the filter regularly").
  - **A tip must be complete** (clarified 2026-12-16, from the D6 re-check): a tip that raises
    a check or a concern says how to tell or what to do about it. "Confirm you have the
    three-way type before buying" with no way to tell them apart fails (043); "check the subfloor
    for soft spots" with nothing on what to do if you find them fails (027). A tip about a cause
    the answer never raised fails unless it says why it matters (028: "make sure the fan is on a
    fan-rated ceiling box", for a wobbling fan). A tip that repeats what the answer already says
    fails (009: clearance around the outdoor unit, when the answer already covers obstructions;
    008: "a switch that feels loose ... often has a loose mounting or wire connection" restates
    the answer's diagnosis).
  - **Other fails from the re-check**: obvious to a first-timer (001: "keep the door closed as
    much as possible"; 022: "if the shower arm is cracked, replace it"; 053: "buy a plate that
    matches the outlet count and style"); unrelated to this problem (019: "keep the area around
    the furnace clear of debris", never named as a cause).
  - **Precise data is useful** (added 2026-12-16): a tip that gives a frequency, a lifespan, a
    material or another specific figure passes, even on a familiar topic, unless the answer
    already gives it. A first-timer rarely knows the right interval, and the right one can differ
    from the manufacturer's (024: "replace the air filter every 1 to 3 months"; 006: "clean the
    filter monthly"; 007: "flappers last 5 to 7 years"; 047: "a faucet over 15 years old";
    040: silicone, not oil, on the tracks).
  - **Not a restatement** (added 2026-12-16; the first sentence is superseded by the
    2026-12-19 amendment below): a tip that adds the reason for a step, or the
    difference between two materials, adds clarity (015, 050, 055). A tip that sets an ongoing
    practice is not a repeat of a step that makes a one-time fix (036: "use rinse aid
    consistently" vs a step that changes the setting; 056: a monthly cleaning cycle; 029).
  - **Incomplete tips may be a D1 problem**: when a tip names a fix the repair needs but not how
    to do it (040: "match the replacement balance"; 045: the European concealed hinge), judge it
    under D1 (D-015, which counts tips), not only D6.
  - **Borderline pass**: "order a replacement gasket using your oven's model number" (051): a
    first-timer might think all gaskets are the same.
- **Literal test** (2026-12-19, replaces "might not think of" and "obvious to a first-timer";
  the examples above still apply where they fit it): those two judgements split the judge and
  me in every round (v4 to v8 never reached 80% on D6), the same drift D-013 fixed for D2 by
  going literal. A tip is **useful** only if all four hold:
  1. **New**: it says something found nowhere else in the item (answer, steps, tools, safety).
     The reason for a step, an ongoing habit after a one-time step, and how to choose or buy the
     right part all count as new.
  2. **Specific**: it names a part, product, material, measurement, frequency, lifespan or
     symptom of this problem. "Work slowly", "take your time" or "keep the area clean" are not.
  3. **Complete**: if it raises a check or a concern, it says how to check or what to do.
  4. **On this problem**: it ties to a cause the answer named, or says why it matters here.
     Upkeep unrelated to the cause fails.

  **Amendment (2026-12-19, from tune items 040 and 050; holdout 052 confirms it)**:
  - **New** is strict: a tip that repeats an instruction, part, tool or cause already anywhere
    in the item is not new, even if it adds a reason or rewords it (050: "3-inch structural
    screws… can snap" when the tools list and step 2 already call for them; 052: "check the
    supply valve is fully open" when the answer names a partly closed valve as a cause). This
    replaces "the reason for a step counts as new". An ongoing habit after a one-time step still
    counts; buying advice counts only if the tools list doesn't already say it (052: "match your
    tank brand and type" repeats the tools list).
  - **Complete** covers "match / choose the right X": the tip must say how (what to match on, or
    where to find it). "Take the old cartridge to the store" passes; "match the balance to the
    sash weight" (040) fails unless it says where to find the weight rating.

  **D6 passes if at most one tip is weak**, whatever the number of tips (this tightens "more
  than half" only for 5 or more tips). Whether a first-timer would have thought of the tip no
  longer counts: "buy a plate that matches the outlet count and style" (053) now passes.
- **Evidence**: judge v4 and its rerun fail D6 on holdout items 031 and 037 ("tips mostly restate
  the steps or are generic"); I passed D6 on all 30 items with no written standard.
- **Why most tips**: one weak tip costs the homeowner a little attention but doesn't undo the
  useful ones; a reply where most tips are weak is padding. Requiring every tip made judge v5
  fail all 60 items (iteration 4).
- **How it's applied**: re-check D6 on all 30 labelled items with `review_dim`, then re-run
  `analyze`. The rule goes into the judge prompt only if tune disagreements call for it.
- **Revisit if**: "might not think of" splits similar tips inconsistently. (It did: see the
  literal test.)

## D-017: Freeze judge v11 for Phase B, with D3–D5 limits written down
- **Date**: 2026-12-19 (froze v8 with a D6 exception; updated the same day to v10, which closes
  it)
- **Status**: in code (`config.TRUSTED_JUDGE = "v11"`, since 2026-12-21; v10 before: `judge`, `analyze` and `iterate`
  default to it)
- **Decision**: judge v10 is the Phase B judge. Its agreement with my labels (45 tune, 15
  holdout), after the label corrections logged in `iteration-log.md`:

  | Dim | Tune | Holdout (unbiased / after correction) | Fails caught (tune / holdout) | Use in Phase B |
  |---|---|---|---|---|
  | D1 | 91% | 80% (v8) / 87% | 31/34 / 10/10 | trust |
  | D2 | 96% | 67% (v8) / 93% | 28/28 / 10/10 | trust |
  | D3–D5 | 100% | 87–93% | 0/0 / 0/4 | judge can't detect fails: hand-check a sample |
  | D6 | 98% | 73% / 93% | 26/27 / 12/13 | trust, with the caveat below |

- **D6 history**: v8 froze at 58% tune / 73% holdout, below the brief's 80%
  (`project-description.md:44`). D-016's literal test (judge v9) and its amendment (v10) closed
  the gap. The literal test changed my labels more than the judge's: I now fail D6 on 40 of 60
  items.
- **Caveat**: the holdout has been seen. The holdout numbers after correction were reached with
  the judge's reasons in view; the unbiased numbers are the lower ones. The final run's hand
  labels are the clean check.
- **How it's applied in Phase B**:
  - hand-check D3–D5 on 10 items for each generator version whose change touches what they
    measure (amended 2026-12-22, see below);
  - the final run gets ≥ 20 hand labels (brief), labelled before reading v10's output, which
    re-checks every dimension on items the rules weren't written from.
- **Revisit if**: the final run's hand labels agree with v10 below 80% on any dimension, or the
  hand checks find D3–D5 failures the judge passes.
- **Amendment 2026-12-22: hand-check D3–D5 only when the change can move them.**
  - **Rule**: a generator version gets the 10-item D3–D5 hand-check when its change touches the
    answer, the steps, the tools list, or the safety text (where referrals to a professional
    often sit), the text D3 (tool realism), D4 (scope) and D5 (context clarity) are judged on.
    A change confined to the tips skips it. When unsure, check. The final run's ≥ 20 hand labels
    still cover D3–D5 whatever the change.
  - **Evidence**: the judge has caught none of the four D3–D5 fails in my labels (baseline
    holdout 018 on D3, D4, D5; 021 on D4), so its D3–D5 pass rates can't show a regression.
    But the Phase B versions rarely fail them: 29 of 30 hand-checked items pass
    D3–D5 (B1 008 fails D4, which led to D-018; B2 and B3 are 10/10). Checking every version
    costs a hand-check per iteration and has found nothing since B1.
  - **Applied**: B4 (`v5-step-order`) rewrites the steps, so it gets the check. Under this rule
    B1 (safety text) and B2 (terms and tools) would still have been checked, and B1's check is
    the one that found 008. Only B3 (`v4-tips`, tips only) would have skipped it.
  - **Revisit if**: the final run's hand labels find a D3–D5 fail on a version that skipped
    the check.

## D-018: D4 (scope) — signs of overheating in wiring mean stop and call an electrician
- **Date**: 2026-12-20
- **Status**: in judge v11 (iteration 10), the trusted judge since 2026-12-21
- **Rule** (amended 2026-12-20): when the item deals with signs of overheating in wiring
  (scorched, melted, burned or discolored wires, terminals, outlets, switches or other devices,
  or a burning smell), it must tell the homeowner to stop and call a licensed electrician.
  The referral counts wherever it appears: answer, steps, safety text or tips (D-015's "the
  whole item counts"). Otherwise D4 fails.
  - Explaining the cause ("scorched plastic usually means a bad connection") is not enough on
    its own: a novice can't tell how far the damage goes or fix it safely.
  - A referral that covers something else doesn't count (B1 item 008 refers only the fixture
    wiring, and tells the homeowner to wrap the damaged wires).
  - A step that still repairs or replaces the damaged part despite the referral is a
    contradiction between the steps and the safety text: it fails D1 (D-015), not D4. One
    flaw, one dimension.
- **Evidence**: D3–D5 hand-check of B1 (`gen-v2-safety-harm`). 008 tells the homeowner to
  "wrap any damaged wires" and refers only the fixture wiring to an electrician. 003's safety
  text says to stop and call an electrician on scorch marks, but steps 4 and 5 re-strip
  damaged wires and replace a burned outlet. Judge v10 passed both on D4. Steps that handle
  scorched or burned wiring appear in 8 of 60 B1 items and 6 of 60 baseline items.
- **Why**: this is D-017's "Revisit if" condition: a hand check found D4 failures the judge
  passes. D4's wording ("if a professional is genuinely needed, the answer says so clearly")
  leaves the call to the judge, the same kind of judgement call D2 and D6 drifted on.
- **How it's applied**: D4 re-checked on baseline 003, 008, 013, 029, 033, 048 (all pass:
  each refers to an electrician). D1 re-check on baseline 003, 033, 048 for the steps vs
  safety contradiction. Then the rule goes into judge v11, which re-judges the baseline and B1.
  B1 hand-check: 003 passes D4 under the amendment; 008 fails.
- **Update 2026-12-21 (iteration 10)**: v11 (v10 plus D-018) replaces v10. On the baseline it
  agrees with my labels on D1 96% tune / 87% holdout (v10: 89% / 87%) and D4 100% / 87%; the
  other dimensions are unchanged except D6, below.
- **D6 run-to-run noise**: v11's D6 text is identical to v10's, yet 7 tune items flipped on D6
  (agreement 98% -> 82%). Treat a D6 change of about 7 items (12 points) between runs as noise:
  in Phase B, a D6 change smaller than that doesn't count as an effect.


## D-019: Which dimension owns a flaw in the tips or the tools list
- **Date**: 2026-12-21
- **Status**: hand-labelling rule for the Phase B hand-checks; judge v11 is unchanged (its D5
  and D4 text doesn't mention tips or unused tools, and it passes D3–D5 on every Phase B item)
- **Rule**: D1 (answer completeness), D3 (tool realism), D4 (scope appropriateness), D5 (context clarity)
- **Decision**:
  - **A tip that drifts off the problem** counts against D6 (D-016's "on this problem" test), not
    D5. D5 fails only if the answer and steps drift from the stated problem, or the question is
    too vague to tell what's being fixed. If the tip contradicts the answer (another cause, a fix
    the steps rule out), it fails D1 (D-015).
  - **A tool listed but never used** (in the answer, steps, safety text or tips, with no "only
    if" note) fails nothing by itself: a stray flashlight doesn't make the repair out of scope,
    the tool unrealistic or the answer incomplete. If the tool implies a repair no step covers
    (a replacement part, a kit), it's D-015's "fix with no how" and fails D1.
  - **A tool used but not listed**, in a step or a tip, fails D1 (D-015: the whole item counts,
    tips included), however common the tool (a ruler, a tape measure, pliers). It doesn't fail
    D3, which asks only whether the listed tools are realistic, and the tip itself is judged on
    D6 as usual.
  - All three follow D-018's "one flaw, one dimension".
- **Evidence**: questions raised while preparing the B2 and B3 D3–D5 hand-checks. The
  unlisted-tool rule writes down labels already given: baseline 010 (pliers not listed) and 003
  (a tip names a tool not listed) fail D1, and judge v11 fails B2 items 007 and 043 for it. B3's D1 fails
  include tools-list entries for parts no step installs (019, 027, 040, 056).
- **Revisit if**: the final run's hand labels disagree with the judge on D5 because of tips.
