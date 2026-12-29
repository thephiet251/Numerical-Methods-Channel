# Lesson 1.0: YouTube text

## Title

Rounding errors: which digits can you trust? | Numerical Methods 1.0

## Description

Every number in numerical methods is rounded somewhere. Learn four rules that the whole course uses: how big a rounding error can be, why error bounds are rounded up, why you keep extra digits until the end, and why subtracting nearly equal numbers destroys accuracy.

0:00 The problem
0:42 Rule 2: round error bounds up
1:18 Rule 3: round only at the end
1:44 Rule 4: avoid close subtractions
2:05 The cure: rewrite it
2:28 Remember

Practice: Compute √2501 − 50 with five significant digits, first directly, then without the subtraction. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, rounding error, significant digits, absolute error, loss of significance, cancellation, error bound, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: √2501 ≈ 50.010, so the direct subtraction gives 0.010 (two digits at best). Rewritten: 1/(√2501 + 50) = 1/100.01 ≈ 0.0099990, and all five digits are correct.
