# Lesson 1.5: YouTube text

## Title

Fixed-point iteration: error and number of steps | Numerical Methods 1.5

## Description

Two error formulas, two jobs. Before you start, predict the number of steps for x = 5/x² + 2 with error 10⁻⁴. While you compute, use the last change to stop much earlier. And learn which numbers to round up and which to round down.

0:00 The problem
0:29 Two formulas
0:42 Before: predict
0:57 During: when to stop
1:17 Compute
1:48 Rounding: which way?
2:05 Remember

Practice: x = ln(x + 2) on [1, 2], x₀ = 1, error at most 10⁻³. When can you stop? Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, fixed point iteration, a priori error, a posteriori error, stopping criterion, contraction factor, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: |g'| = 1/(x + 2) ≤ 1/3 = q, so stop when the change is at most 2 × 10⁻³. x₁ = 1.098612, x₂ = 1.130954, x₃ = 1.141338, x₄ = 1.144649, x₅ = 1.145702: the last change is 0.0011, so stop at x₅ ≈ 1.146.
