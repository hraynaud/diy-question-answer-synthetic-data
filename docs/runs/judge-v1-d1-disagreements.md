# Judge v1: D1 disagreements on `tune`

Run `gen-v1.1-baseline`, judge `prompts/judge/v1.yaml`. The 10 tune items where the judge failed
D1 `answer_completeness` and I passed it. Full item text is in
[`runs/gen-v1.1-baseline/items.md`](../../runs/gen-v1.1-baseline/items.md).

**Limitation:** judge v1 outputs only 0/1 scores and no reasoning. The "Likely trigger" column is
a hypothesis from reading the item against the v1 rubric. It is not what the judge said.

## Hypotheses

- **D1 counts tips and safety.** The v1 D1 rubric says a complete answer includes
  "tools, concrete steps, safety, a useful tip". The judge is told to be "strict", so it may fail
  D1 whenever it fails the tips (D6) or the safety info (D2). This fits the overlap: 5 of the 10
  items (001, 006, 007, 015, 047) also fail D6 on the judge, and 015 also fails D2.
- **Jargon rule too broad.** The D-012 rule fires on everyday part names. Several steps name
  ordinary household parts (flapper, wax ring, closet flange, newel post, bonnet nut, impeller)
  without saying what they are. D-012 was meant for parts like the inducer pressure switch.
- **Short answer looks incomplete.** The judge reads a short answer as one that "stops short".
  051 has 3 steps and leaves the latch and springs to a technician.

## Items

| Item | Topic | Judge D1 / D6 / D2 | Likely trigger | Your note: why the judge is wrong (or right) |
|---|---|---|---|---|
| 001 | Fridge not cooling | 0 / 0 / 1 | D1 counts tips and safety (generic tips: "keep the door closed", "avoid overfilling"). Jargon rule too broad is unlikely: the evaporator fan has a location, and thermistor and compressor relay only name causes. |  |
| 006 | Dishwasher not draining | 0 / 0 / 1 | D1 counts tips and safety (tip "clean the filter monthly" is generic). Jargon rule too broad: "sump area", "knockout plug", "impeller" are acted on with no description. |  |
| 007 | Toilet running | 0 / 0 / 1 | D1 counts tips and safety (tip 3 restates step 5). Jargon rule too broad: "fill valve", "float", "overflow tube" are acted on and only partly described. |  |
| 008 | Light switch dead | 0 / 1 / 1 | Unclear. Possibly short answer looks incomplete: it stops at "call an electrician" for the ceiling box, or the tools list "15A or 15A-rated". |  |
| 012 | Kitchen faucet drip | 0 / 1 / 1 | Jargon rule too broad: "valve seat", "cartridge or stem", "retaining nut". Step 2 asks the homeowner to identify one of 4 faucet types with no guidance. |  |
| 015 | Interior door sticking | 0 / 0 / 0 | D1 counts tips and safety (fails D2 and D6 too). Inconsistency: the tools list "four-inch hinge screws" but step 2 says three-inch. |  |
| 027 | Toilet leak at base | 0 / 1 / 1 | Jargon rule too broad: "closet flange" and "closet bolts" are acted on with no description. |  |
| 047 | Stiff faucet handle | 0 / 0 / 1 | D1 counts tips and safety. Jargon rule too broad: "bonnet nut", "cartridge or stem". |  |
| 050 | Wobbly stair railing | 0 / 1 / 1 | Jargon rule too broad: "newel post", "balusters", "stair stringer", "blocking". Step 4 (bolting the post to framing) may read as too thin. |  |
| 051 | Oven door not sealing | 0 / 1 / 1 | Short answer looks incomplete: 3 steps, and broken springs or latch are left to a technician. |  |

## Reading the pattern

- If "D1 counts tips and safety" holds, the first v2 change is to take "safety, a useful tip"
  out of D1, so D1 judges only whether the repair can be completed. D2 and D6 already score
  those parts. This would hit 001, 006, 007, 015 and 047 at once.
- If "Jargon rule too broad" holds, D-012 needs a line saying that common household parts a
  homeowner can find without help (flapper, wax ring, filter) don't count. Only specialist parts
  do.
- To stop guessing, judge v2 could return a short reason for each failed dimension. That changes
  the judge's output format, so log it in `iteration-log.md` as its own change.
