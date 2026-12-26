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

## Framing: impedance mismatch between the human and the judge

Use the electrical sense: where two parts with different impedances meet, part of the signal
reflects back instead of passing through. Here the human and the judge are the two parts and the
rubric is the joint. Whatever one of us checks and the rubric doesn't put into words doesn't
cross over. (Readers from software will think of object-relational impedance mismatch; one
sentence pointing to the electrical sense will help.)

### Each side reads a different signal
- **I read items against real houses.** My best catch, 030 (window drafts), came from looking at a
  window in my own house: the weatherstrip it describes isn't what most windows have, and the
  adhesive V-strip it names can't go in a groove.
- **The judge reads items against themselves**: contradictions, counts that don't match (056: 3
  cups of vinegar in the tools list, 5 in the steps), steps in the wrong order.

### Phase A was the matching network
- Making the rules literal moved us toward each other, and it changed my labels more than the
  judge's ("name the harm in plain words"; the four tip tests; 32 of 60 D6 labels re-done).
- Agreement went from 50% to at least 82% on every dimension on the baseline.

### The blind final run showed where the match stopped
- It held wherever a rule existed: D2–D6 at 95–100%.
- On D1 it fell to 65%. "Does this fit a real house?" was never written into the rubric, and the
  judge caught none of my 4 D1 fails (030 weatherstrip, 048 attic assumed, 060, 044 frost
  contradiction). It failed 3 items I had passed (007, 056, 059), all on flaws visible in the text.
- **Length widened the gap.** Items doubled in length (420 to 924 words), so my check for
  contradictions got slower and less reliable while the judge's doesn't tire. Phase B pushed our
  strengths further apart.

### Where the metaphor strains
- **It isn't only between human and LLM.** Sonnet and Opus disagreed too: on the final run my D1
  fails overlapped Opus on one item (044) and Sonnet on none, and the two models shared two. A
  stronger judge agreed with me less (D1 55% vs 65%). Each labeler reads the same text against a
  different reference.
- **Matching isn't correctness.** Perfect agreement would only mean we make the same calls, and
  we could both be wrong. On 055 (ceiling-wall crack) I'd have reached the right label for a
  reason my own rules don't support; the reason that does (truss uplift) took framing knowledge I
  didn't have. The real reference is a tradesperson or a repair actually carried out, and the
  project had neither. So there are two mismatches: me against the judge, and both of us against
  the real world.

### Possible arc
1. Two labelers, one rubric.
2. Phase A: build the matching network (the literal rules).
3. The blind run: what reflected back.
4. Why a stronger judge didn't help (J1).
5. What would close the gap: a domain where a source text settles what's right, or checks
   against the real world.
