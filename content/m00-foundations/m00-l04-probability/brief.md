---
lesson_id: M00-L04
title: Probability
module: M00
brief_status: approved
outcomes: [OUT-M00-04]
objectives:
  - "You will be able to compute the probability of an event with equally likely outcomes as favourable outcomes divided by all outcomes, and use the complement rule P(not A) = 1 - P(A)."
  - "You will be able to combine probabilities with the multiplication rule for independent events and the addition rule for events that cannot happen together."
  - "You will be able to compare a theoretical probability with the relative frequency from a seeded simulation and explain why more trials usually bring them closer."
prerequisites: [M00-L02]
recommended: []
duration_minutes: 75
difficulty: beginner
context_examples:
  primary:
    region: global
    description: "A fair six-sided die and a fair coin: the cleanest setting where every outcome can be listed and counted."
  alternatives:
    - region: india
      description: "A cricket toss before a match: the chance of winning the toss twice in a row, and the chance of losing at least once."
    - region: global
      description: "A spam filter's view of e-mail: if 2 out of every 100 messages are spam (synthetic rate), what is the chance a random message is not spam?"
datasets: []
resources_to_verify: [RES-PYDOCS-RANDOM-MODULE, RES-THINKBAYES2-CH01]
misconceptions:
  - "Gambler's fallacy: after five heads, tails is 'due'; independent tosses do not remember the past."
  - "Two possible outcomes always means 50/50 (for example 'either it rains or it does not')."
  - "Adding probabilities of events that can happen together, which can give a probability above 1."
  - "Expecting a small simulation to match the theoretical value exactly; relative frequency varies, more so with few trials."
  - "Treating dependent events (drawing cards without putting them back) as independent."
exercise_plan:
  warm-up: "Objective 1: set p_high = ... for a die showing 5 or 6, and p_not_six = ... using the complement rule. Check: abs(p_high - 1/3) < 1e-9 and abs(p_not_six - 5/6) < 1e-9."
  practice: "Objective 2: set p_two_tosses = ... for winning two independent tosses, and p_one_or_two = ... for a die showing 1 or 2. Check: p_two_tosses == 0.25 and abs(p_one_or_two - 1/3) < 1e-9."
  challenge: "Objective 3: set expected_sixes = ... for 600 rolls; then run the provided seeded simulation cell (the learner only changes n_trials) with n_trials at least 10000. Check: expected_sixes == 100, n_trials >= 10000 and abs(estimate - 1/6) < 0.01."
quiz_focus:
  - "Probability that a die shows an even number (single-choice) -- objective 1"
  - "After five heads in a row, the chance of heads next (single-choice; gambler's fallacy) -- objective 2"
  - "P(heads AND six) for a coin and a die (single-choice; multiplication rule) -- objective 2"
  - "Why did 60 seeded simulated rolls not give exactly 10 sixes? (single-choice; relative frequency varies; the real count comes from running the cell) -- objective 3"
  - "True/false: a probability of 1.2 is possible if two events are both likely (false) -- objective 1"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 10
accessibility:
  - "Sample spaces are listed as text (1, 2, 3, 4, 5, 6) and as a small table for two tosses, not only as a picture."
  - "Simulation results are printed as numbers (count and relative frequency), with no chart required to follow the lesson."
  - "Probabilities are always given both as a fraction and as a decimal (1/6, about 0.167)."
  - "Defined terms: outcome, event, sample space, probability, complement, independent, relative frequency, simulation, seed."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M00-L04 Probability

## Summary
Learners compute simple probabilities by counting, combine them with the multiplication and addition rules, and see a seeded simulation approach the theoretical value. Probability is the language of uncertainty used in statistics (M03) and in every model that predicts.

## Learner profile and prerequisites
- Needs M00-L02 (fractions, formulas). No probability assumed.
- Must not assume Python loops, imports or functions (M01). The simulation cell is pre-written; learners run it and change one number. The lesson says plainly that they are not expected to understand its code yet (M01-L05, M01-L08).

## Learning objectives
1. Counting probability and complement. Evidence: warm-up; quiz q1, q5.
2. Multiplication and addition rules. Evidence: practice; quiz q2, q3.
3. Theory versus simulation. Evidence: challenge; quiz q4.

## Context examples
- **Primary (global):** die and coin.
- **Alternatives:** cricket toss (India); spam rate (global, synthetic).

## Teaching sequence
1. Hook (3 min): "Will it rain?" versus "will the die show 6?" 2. Outcomes, events, sample space; P = favourable / total; 0 to 1 (12 min).
3. Complement rule (8 min). 4. Independent events and the multiplication rule; mutually exclusive events and the addition rule (15 min).
5. Simulation with a fixed seed: 60 versus 10000 rolls; relative frequency (12 min). 6. Exercises and quiz (25 min).

## Common misconceptions
See the front matter; "Common mistakes" covers the gambler's fallacy, false 50/50, adding overlapping events and expecting exact agreement.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Float answers checked with a tolerance; the simulation uses `random.seed(...)`, so the check is deterministic.

## Quiz plan
Five items as in `quiz_focus` (2 + 2 + 1). The count of sixes quoted in q4 must come from actually running the seeded cell when drafting.

## Notebook plan
Standard library only (`random` with a fixed seed). Cells: counting demos, a pre-written seeded simulation cell, three exercise pairs, quiz, summary. Under 10 s; fits the in-browser runner (D-053). No data files.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-RANDOM-MODULE -- Python docs, `random` (incl. examples) | link, look-ahead | PSF-2.0 expected (unverified for this page) |
| RES-THINKBAYES2-CH01 -- *Think Bayes* 2nd ed., ch. 1 "Probability" | link only; uses pandas, read for ideas | expected CC BY-NC-SA (unverified) |
No datasets; all values synthetic.

## Accessibility and low-bandwidth
See the front matter. No video; no images are required.

## Risks and open questions
1. Think Bayes ch. 1 is written for readers who know pandas; it is a stretch resource. A plain-language, openly licensed probability text was not found on the preferred hosts.
2. Conditional probability is left to M03 to keep this lesson within 75 minutes. Confirm.

## Owner approval
Pending.
