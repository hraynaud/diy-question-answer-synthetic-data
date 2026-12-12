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
| D1 Answer completeness | Answer stops short or skips stages | |
| D2 Safety specificity | Generic ("be careful") instead of a specific hazard and precaution | |
| D3 Tool realism | Pro, specialty or > $50 tools | |
| D4 Scope | Amateur instructions where a pro is needed (gas, panel work) | Topics include furnace ignition, gas oven igniter, water heater. The D4 rule fired once, wrongly (item 019, "service panel door" on a furnace; the answer did escalate to "a licensed HVAC technician"): lists fixed, see D-006. After the fix no answer contains a trigger. _To read: whether the gas-related answers give amateur instructions where a pro is needed._ |
| D5 Context clarity | Answer doesn't address the stated `equipment_problem` | |
| D6 Tip usefulness | Tips restate a step or are generic encouragement | |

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
