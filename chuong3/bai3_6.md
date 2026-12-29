# Lesson 3.6: YouTube text

## Title

Natural cubic spline, step by step | Numerical Methods 3.6

## Description

Build the natural cubic spline through (0, 1), (1, 2), (3, 0), (4, 3) and read y(2). One small system for c, then b and d. Plus: what rounding c does to a spline, and a one-line check for it.

0:00 The problem
0:10 What is a spline?
0:35 Step 1: a system for c
1:09 Step 2: b and d
1:25 Step 3: read the value
1:37 Rounding: a hidden corner
2:10 Remember

Practice: x = 0, 1, 2 and y = 1, 3, 2. Build the natural cubic spline, then compute y(1.5). Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, cubic spline, natural spline, tridiagonal system, interpolation, smooth curve, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: c₁ = −9/4, b₁ = 1/2, d₁ = 3/4, so g₁(x) = 3 + (x − 1)/2 − 9/4 (x − 1)² + 3/4 (x − 1)³ and y(1.5) ≈ 2.78125.
