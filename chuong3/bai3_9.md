# Lesson 3.9: YouTube text

## Title

Why more points can be worse: the Runge effect | Numerical Methods 3.9

## Description

You would expect more points to give a better polynomial. For this harmless-looking function, they make it worse. See the oscillation, compare with a spline, and learn why high-degree polynomials also multiply every rounding error.

0:00 The problem
0:41 Eleven points
1:13 Rounding errors grow, too
1:49 Remember

Practice: f(x) = 1/(1 + x²) at the nodes −1, 0, 1. Find the interpolating parabola, and compare it with f at x = 0.5 and at x = 2. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, runge phenomenon, high degree interpolation, spline vs polynomial, lebesgue constant, rounding error, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: P₂(x) = 1 − x²/2. At 0.5: 0.875 against 0.8. At 2 (outside the nodes): −1 against 0.2, which is useless.
