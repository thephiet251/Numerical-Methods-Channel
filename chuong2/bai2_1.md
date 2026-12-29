# Lesson 2.1: YouTube text

## Title

Why pivoting matters: a tiny pivot ruins the answer | Numerical Methods 2.1

## Description

Solve one small system twice with four decimals. Divide by a tiny pivot and x₁ comes out as 0. Swap the two equations first, and the same four decimals give the right answer. See exactly where the rounding error grows.

0:00 The problem
0:55 Rounding: where it grows
1:16 Person 2: swap first
1:52 Why not a tiny pivot?
2:14 Tiny pivot or large pivot
2:37 Remember

Practice: 0.002x₁ + 4x₂ = 4.002, x₁ + x₂ = 2, with three significant digits. Solve it with and without swapping. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, partial pivoting, gaussian elimination, rounding error, small pivot, numerical stability, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: Exact solution (1, 1). Without swapping the factor is 500, everything rounds to −2000x₂ = −2000, so x₂ = 1.00 and x₁ = 0/0.002 = 0. After swapping, 4.00x₂ = 4.00, so x₂ = 1.00 and x₁ = 1.00.
