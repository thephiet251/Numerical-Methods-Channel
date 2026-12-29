# Lesson 6.2: YouTube text

## Title

Why the explicit scheme explodes when λ > 1/2 | Numerical Methods 6.2

## Description

The same rod, a slightly bigger time step, and the temperature goes negative, then wild. Find the reason in one coefficient, and see how a rounding error of 10⁻¹⁶ destroys a perfect calculation after 34 steps.

0:00 The problem
0:22 Teeth
0:38 The middle weight
1:05 Rounding: the seed of the explosion
1:31 34 steps later
2:01 Remember

Practice: u_t = 2u_xx on (0, 1), h = 0.1. What is the largest stable time step k? How many steps do you need to reach t = 1? Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, stability, explicit scheme, heat equation, cfl condition, round-off error growth, finite differences, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: λ = 2k/0.01 ≤ 1/2, so k ≤ 0.0025. You need 400 steps.
