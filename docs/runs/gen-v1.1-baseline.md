# Run notes: gen-v1.1-baseline

| | |
|---|---|
| Run | `gen-v1.1-baseline` |
| Prompt | `prompts/generator/v1.1-baseline.yaml` (v1 plus a per-item topic, [D-008](../decisions.md#d-008-regenerate-the-baseline-with-a-per-item-repair-topic)) |
| Model | `anthropic/claude-haiku-5-5` |
| Date generated | 2026-12-09 |
| Items | 60 generated, 0 errors (12 per category, 60 distinct topics) |
| Data | `runs/gen-v1.1-baseline/step1_generated.jsonl` (not committed: `runs/*/` is gitignored) |
| Replaces | [`baseline`](baseline.md) (v1), which failed the gate |

## Observations by dimension

| Dim | What fails (brief) | What I see in this run |
|---|---|---|
| D1 Answer completeness | Answer stops short or skips stages | 7 of 30 fail (019, 024, 031, 037, 040, 043, 057). The answer names parts a homeowner is unlikely to know without saying what the part is, what it looks like or where to find it. Examples: 019 "look at the inducer motor and pressure switch tubing for blockages"; 024 "adjusting dampers in the ductwork … zone damper". Contrast: 019 also explains "the flame sensor, a thin metal rod near the burners", which passes. See D-012. |
| D2 Safety specificity | Generic ("be careful") instead of a specific hazard and precaution | 8 of 30 fail (008, 009, 012, 013, 022, 024, 031, 053). Many are borderline: they fail on a strict reading of the stated-hazard rule even when the hazard is fairly obvious (electric shock, flooding). Examples: 009 "Do not work with wet hands …" implies shock but doesn't say it. 012 "Shut off the water supply before disassembling anything, and keep a towel in the sink to protect fixtures and catch small parts" names no hazard, and the towel is a tip, not a safety precaution. 022 "Avoid mixing vinegar with bleach or other cleaners …" suggests several hazards (toxic gas, burns) but names none. Strict by design, see D-013. |
| D3 Tool realism | Pro, specialty or > $50 tools | 0 of 30 fail. Tool lists are all household or hardware-store items. 036 was first failed because step 4 mentions "a commercial dishwasher cleaner". Relabelled pass on 2026-12-12: it's a store-bought cleaner offered as an alternative to vinegar, and D3 covers `tools_required` only. |
| D4 Scope | Amateur instructions where a pro is needed (gas, panel work) | 0 of 30 fail. The gas answers stay within DIY scope and escalate where they should (e.g. 021: gas valve repairs go to a licensed technician; 049 ends with a soapy-water leak test). Borderline, read but not labelled: 034 (blank thermostat) has the homeowner reseat thermostat wiring and test for power "at the furnace control terminals if you are comfortable doing so", while its safety text says to cut power first; the only safeguard against miswiring is a photo of the wires. The D4 gate rule fired once, wrongly (019, "service panel door" on a furnace; the answer escalated): lists fixed, see D-006. |
| D5 Context clarity | Answer doesn't address the stated `equipment_problem` | 0 of 30 fail. Every answer addresses the stated `equipment_problem`. |
| D6 Tip usefulness | Tips restate a step or are generic encouragement | 0 of 30 fail. No generic encouragement; tips are task-specific. One tip repeats a step: 022 "Use a cloth between the wrench and the shower arm…" repeats step 1's "wrap a cloth around the connection and use an adjustable wrench gently". Still a pass: 1 of 4 tips repeats a step, and the other 3 add something new (cleaning interval, a corroded shower arm, the water heater's dip tube). Rule as applied: D6 fails only if the tips mostly repeat steps or are generic. |

## Thresholds re-checked against this run (D-008 follow-up)

| Rule | Decision | Still fits? |
|---|---|---|
| Lengths (`MIN_ANSWER_LEN` 100, `MIN_QUESTION_LEN` 40, `MIN_TIP_LEN` 40) | D-001, D-002 | Yes, 0 rejections. Min / median: question 82 / 146, answer 230 / 518 (v1: 147 / 391), tip 55 / 103. No one-sentence answers this time. |
| `MIN_SAFETY_LEN` 80 | D-003 | Yes, 0 rejections (min 173, median 277) |
| Generic safety phrases (strip and measure) | D-004 | Yes, 0 rejections |
| D4 triggers and escalation | D-006 | After the 2026-12-09 fix, yes (1 false rejection before it) |

## Other observations

## Gate result (Step 2)

From `runs/gen-v1.1-baseline/step2_report.json`, 2026-12-09. **Passed.**

| | |
|---|---|
| Passed | **60 of 60** (needs ≥ 50). First run: 59, item 019 dropped by `d4_escalation` (false rejection, fixed) |
| Duplicates removed | 0 (v1: 12) |
| Category shares (≥ 18%) | 12 each, 20% each |
| Drops per check | 0 on every check |

## Links

- All 60 items, readable: `runs/gen-v1.1-baseline/items.md` (not committed)
- Rule and threshold decisions: [`../decisions.md`](../decisions.md)
- Prompt iterations: [`../../iteration-log.md`](../../iteration-log.md)
