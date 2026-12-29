# Lesson 1.5: YouTube text

## Title

Fixed-point iteration: a priori and a posteriori error | Numerical Methods 1.5

## Description

Two error estimates, two jobs. The a priori estimate predicts the number of steps for x = 5/x² + 2 with error 10⁻⁴, before you start. The a posteriori estimate uses the last change to stop much earlier. With key-by-key instructions for a pocket calculator: Ans, CALC and the stored variables A and B.

0:00 The problem
0:29 Two error estimates
0:44 A priori: predict n
0:59 Calculator: solve for n
1:18 A posteriori: when to stop
1:40 Calculator, way 1: Ans
1:59 Calculator, way 2: CALC
2:24 Press CALC, then = = =
2:55 Compute
3:28 Rounding: which way?
3:44 Remember

Practice: x = ln(x + 2) on [1, 2], x₀ = 1, error at most 10⁻³. When can you stop? Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, fixed point iteration, a priori error, a posteriori error, stopping criterion, contraction factor, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: |g'| = 1/(x + 2) ≤ 1/3 = q, so stop when the change is at most 2 × 10⁻³. x₁ = 1.098612, x₂ = 1.130954, x₃ = 1.141338, x₄ = 1.144649, x₅ = 1.145702: the last change is 0.0011, so stop at x₅ ≈ 1.146.
