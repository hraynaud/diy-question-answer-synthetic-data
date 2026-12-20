# Blog notes: calibrating an LLM judge for DIY repair answers

Raw material for a blog article about this project. My takeaways come first, then evidence from
the project for each one (numbers from `iteration-log.md`, rules from `docs/decisions.md`).

## Main takeaways

- **Labelling is the most time-consuming part**, and it goes wrong in a few ways:
  - **Vague rules lead to inconsistent labels.**
  - **Not evaluating each example patiently against the rubric.** It's easy to skim and go
    with a first impression.
  - **Not eliminating fuzzy logic.** The judge works best when every decision is binary: a
    thing either is or isn't there, and it passes or fails on an explicit rule.
  - **Confusing my own judgement with the stated criteria.** That let me introduce
    inconsistencies, and even contradictions, into my own labels.
- **Key insight: establishing judge reliability is about removing ambiguity.** The goal is to
  dampen the judge's stochastic nature by limiting how much its answers can vary across
  near-identical inputs.

## Evidence from the project

### Labelling takes the most time
- Phase A took 10 judge prompt versions and 4 identical reruns over 9 iterations. Most of the
  time went to re-checking my own labels, not to writing prompts.
- The labels grew from 30 to 60 items and were re-checked dimension by dimension many times,
  with a `review_dim` tool built to re-check one dimension, and later one list of items.

### Vague rules lead to inconsistent labels
- **D6 (tip usefulness) under "would a first-timer think of it?"**: judge v4 to v8 never got
  above 58% agreement on tune. Each prompt change moved the error between too strict (v5 failed
  all 60 items) and too lenient.
- **The same rule, made literal** (a tip must be new, specific, complete and on the problem;
  at most one weak tip): agreement went to 98% on tune and 93% on holdout (judge v10).
- The literal test changed my labels far more than the judge's. I re-labelled 32 of 60 items
  on D6, going from 5 fails to 35. The judge's D6 pass rate barely moved (63% to 60%).

### Not evaluating each example patiently
- After reading judge v10's reasons, I found holdout items that broke a rule I had just
  written. 025's tip repeats the "trim-head screws" already in the tools list, the exact
  pattern I'd failed on 050. I had labelled it before reading the rule's examples closely.
- In one D1 pass, three items (010, 044, 046) broke rules I had already written: a tool used
  but not listed, an undescribed part, a fix with no how.

### Binary rules beat fuzzy ones
- **D2 (safety) went from a judgement call to a word test.** First: "is the hazard obvious
  enough?" Then: "name the harm in plain words: shock, fire, burns, cuts, flooding…".
  "Avoid electrical hazards" now fails, "so you don't get a shock" passes. I'd been reading
  "electrical hazards" as shock, because a human can, but a model can't be relied on to make
  the same call every time. With the strict rule, D2 agreement reached 96% on tune and 93% on
  holdout.
- **The gray areas were the real problem.** "Don't work with wet hands" implies shock, but
  could mean a slip or a weak grip. "Never mix bleach and ammonia" could be fumes, burns or an
  explosion. Naming the hazard, however obvious it seems, was the only rule that resolved them
  all.

### My judgement vs the stated criteria
- **027 (toilet wax ring)**: I passed D2 because "sewage contamination is the hazard". Later I
  failed 020 because "crystalline silica" names a substance, not a harm. Both are the same
  pattern, so one of the two labels was wrong. Under the written rule, both fail.
- **015 (sticking door)**: my reading of a tip ("the homeowner could overshoot while planing")
  was more generous than the tip's wording. I first passed it on what the tip meant, then
  failed it on what it said.
- **Damage to the part**: I was tempted to count "a metal scraper can gouge the tub" as a
  safety hazard. It's a real cost, but my own earlier rule (D-013) put it in tips, to keep D2
  about the person and the home.

### Reducing the judge's variance
- **Identical reruns differ.** v7 and its rerun disagreed on several D6 items, so the
  agreement numbers carry noise of a few points. The model has no temperature control.
- **Literal rules reduce the variance**: the judge can only vary within the room the rule
  leaves it. A precise rule gives it less room, so near-identical inputs get the same verdict.
- **Examples in the prompt need care.** I once quoted a holdout item as an example in the
  judge prompt, and replaced it with a made-up one, since quoting it would leak the answer.

## Process lessons (possible sections)
- **Tune vs holdout**: change the judge only from tune disagreements, and log the unbiased
  holdout numbers before any label correction. Once the holdout has been seen, it's no longer
  a clean test (v10 D6 holdout: 73% unbiased, 93% after corrections).
- **Agreement can mislead**: when I pass almost everything, 90% agreement can mean the judge
  catches none of my fails. Report "fails caught" and "passes kept" alongside agreement.
- **Write each rule down as a decision, with examples**, and keep the reason it changed.
  D-013 to D-016 became the rubric that both I and the judge apply.
