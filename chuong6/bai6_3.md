# Lesson 6.3: YouTube text

## Title

The implicit scheme: stable for every step | Numerical Methods 6.3

## Description

With λ = 1 the explicit scheme explodes. The implicit one solves a small system at each step and stays calm, whatever the step. But stable is not the same as accurate, and rounding still tells you something.

0:00 The problem
0:10 One small change
0:27 First step
0:50 Second step
1:01 Stable, but accurate?
1:25 Why it is stable
1:40 Rounding errors shrink
2:21 Remember

Practice: u_t = u_xx, ends at 0, start 4x(1 − x), h = 0.25, k = 0.0625. Take one implicit step. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, implicit scheme, heat equation, unconditional stability, tridiagonal system, finite differences, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: λ = 1: 3a − b = 0.75 and −2a + 3b = 1, so a = 13/28 ≈ 0.4643 and b = 9/14 ≈ 0.6429.
