---
lesson_id: M00-L05
title: Slopes and derivatives (intuition only)
module: M00
brief_status: approved
outcomes: [OUT-M00-05]
objectives:
  - "You will be able to compute the slope of a straight line from two points as change in output divided by change in input, and state its units (for example km per hour)."
  - "You will be able to estimate the slope of a curve at a point with (f(x + h) - f(x)) / h for shrinking h, and describe the derivative as the value these slopes approach."
  - "You will be able to use the sign of a slope to decide in which direction to change x so that a function gets smaller, and take one gradient-descent step x_new = x - step_size * slope."
prerequisites: [M00-L02]
recommended: []
duration_minutes: 60
difficulty: beginner
context_examples:
  primary:
    region: india
    description: "A suburban train's distance from the starting station over time (synthetic timetable): average speed between two stations is a slope; the speedometer reading is the derivative."
  alternatives:
    - region: global
      description: "Walking downhill in fog: you cannot see the valley, but you can feel which way the ground slopes under your feet and step that way (the idea behind gradient descent)."
    - region: global
      description: "A small business's cost curve: how much the cost changes if production goes up by one more unit."
datasets: []
resources_to_verify: [RES-PYDOCS-TUTORIAL-FLOAT, RES-NUMPY-GRADIENT]
misconceptions:
  - "Computing slope as y / x at one point instead of the change in y divided by the change in x between two points."
  - "Thinking a curve has one slope everywhere; its slope depends on the point."
  - "Setting h = 0 directly, which divides by zero; the derivative is what the slopes approach as h gets small."
  - "Believing a smaller h is always better; extremely small h (like 1e-15) gives wrong answers because of floating-point rounding."
  - "Moving in the direction of the slope to make a function smaller; you move against it (a negative slope means increase x)."
exercise_plan:
  warm-up: "Objective 1: the train is 60 km out after 1 hour and 180 km out after 3 hours. Set speed = ... as one expression. Check: speed == 60."
  practice: "Objective 2: for f(x) = x ** 2 at x = 3, set slope_h1 = ... with h = 0.1 and slope_h2 = ... with h = 0.001, then derivative_guess = ... as a whole number. Check: abs(slope_h1 - 6.1) < 1e-9, abs(slope_h2 - 6.001) < 1e-6, derivative_guess == 6."
  challenge: "Objective 3: for f(x) = (x - 4) ** 2 the slope at x = 1 is -6 (given). Set direction = ... to +1 or -1 and x_new = ... after one step with step size 0.1. Check: direction == 1 and abs(x_new - 1.6) < 1e-9."
quiz_focus:
  - "Slope through (0, 2) and (4, 10) (single-choice; y/x misconception) -- objective 1"
  - "Predict the output of print((2.01 ** 2 - 2 ** 2) / 0.01), rounded as shown by the validator (predict-output, executed by the validator) -- objective 2"
  - "Why not just put h = 0? (single-choice) -- objective 2"
  - "The slope at x is +3. To make f smaller, should x go up or down? (single-choice) -- objective 3"
  - "True/false: at the lowest point of a smooth U-shaped curve the slope is 0 -- objective 3"
notebook:
  cpu_only: true
  extra_packages: []
  colab_primer: false
  estimated_runtime_seconds: 5
accessibility:
  - "The secant-line and tangent-line diagram has a full text description, and the shrinking-h slopes are also printed as a table."
  - "No information is carried by colour alone; lines in diagrams are labelled directly."
  - "Formulas are written in Python syntax as well as words, so they can be read aloud consistently."
  - "The lesson says clearly that it is intuition only: no calculus rules or symbols beyond f(x) and h are required."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M00-L05 Slopes and derivatives (intuition only)

## Summary
Learners build an intuition for rates of change: slope of a line, slope of a curve at a point estimated numerically, and how the sign of a slope tells you which way to go downhill. This is the one idea from calculus that model training (gradient descent) needs.

## Learner profile and prerequisites
- Needs M00-L02 (functions, straight lines, slope from a table). No calculus assumed or taught formally.
- Must not assume Python `def`, loops or lists. Exercises are arithmetic expressions; any table of shrinking h is pre-written and printed.

## Learning objectives
1. Slope of a line with units. Evidence: warm-up; quiz q1.
2. Numerical slope of a curve; derivative as a limit idea. Evidence: practice; quiz q2, q3.
3. Sign of the slope and one gradient-descent step. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** suburban train distance over time (synthetic numbers).
- **Alternatives (global):** downhill in fog; a cost curve.

## Teaching sequence
1. Hook (3 min): average speed versus speedometer speed. 2. Slope of a line as rise over run, with units (10 min).
3. Curves: slope between two close points; shrink h; the value the slopes approach (15 min).
4. Floating-point caution: very small h goes wrong (5 min). 5. Downhill rule and one step of gradient descent (10 min). 6. Exercises and quiz (17 min).

## Common misconceptions
See the front matter; "Common mistakes" covers y/x, h = 0, too-small h and moving with the slope instead of against it.

## Exercise plan
Warm-up -> objective 1, practice -> objective 2, challenge -> objective 3 (front matter). Float answers checked with tolerances; the challenge gives the slope so no derivative rules are needed.

## Quiz plan
Five items as in `quiz_focus` (1 + 2 + 2). The predict-output item is executed by the validator so the exact float shown is real.

## Notebook plan
Standard library only. Cells: slope demo, a pre-written printed table of slopes for h = 0.1, 0.01, 0.001 and one tiny h (all values produced by running the cell), three exercise pairs, quiz, summary. Seconds to run; fits the in-browser runner.

## Resources and licences
| Resource | Use | Licence |
|---|---|---|
| RES-PYDOCS-TUTORIAL-FLOAT -- Python tutorial, "Floating-Point Arithmetic: Issues and Limitations" | link (for the tiny-h caution) | PSF-2.0 expected (unverified for this page) |
| RES-NUMPY-GRADIENT -- NumPy reference, `numpy.gradient` | link, look-ahead (intermediate) | BSD-3-Clause expected (unverified for docs) |
No datasets; all values synthetic.

## Accessibility and low-bandwidth
See the front matter. One small SVG; no video.

## Risks and open questions
1. Neither resource is a beginner explanation of derivatives; a free, openly licensed calculus text (for example an OpenStax chapter) would fit better, but its host was not reachable from this container. Owner to decide.
2. "Intuition only" means no derivative rules (power rule etc.). Confirm that M04 does not expect them.

## Owner approval
Pending.
