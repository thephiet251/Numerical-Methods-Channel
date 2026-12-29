# Lesson 1.5: YouTube text

## Title

Fixed-point iteration: which form x = g(x) works? | Numerical Methods 1.5

## Description

Write 5x³ − 20x + 3 = 0 as x = g(x) in three ways. Only one of them works. Test the derivative, draw the cobweb, compute the steps on a calculator, and see why a small rounding error in the middle does not spoil the answer.

0:00 The problem
0:11 Three forms
0:32 The cobweb
0:46 The test
1:14 Compute with Ans
1:34 Rounding in the middle
2:01 Remember

Practice: x³ − x − 1 = 0 on [1, 2]. Which form works: x = x³ − 1 or x = ∛(x + 1)? From x₀ = 1.5, compute x₄. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, fixed point iteration, contraction, cobweb diagram, convergence, nonlinear equations, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: For x³ − 1 the derivative 3x² is at least 3, so it fails. For ∛(x + 1), |g'| ≤ 1/(3∛4) ≤ 0.211. x₁ = 1.357209, x₂ = 1.330861, x₃ = 1.325884, x₄ = 1.324939.
