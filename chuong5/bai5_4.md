# Lesson 5.4: YouTube text

## Title

When the step is too big, the solution blows up | Numerical Methods 5.4

## Description

The true solution of y′ = −10y dies out quietly. Euler's method with h = 0.25 explodes. Find the exact limit for the step, and watch one rounding error of a millionth grow to 11.

0:00 The problem
0:32 Four steps
0:52 The limit
1:23 Rounding errors: they grow or die
1:57 Remember

Practice: y′ = −5y, y(0) = 1, solved with Euler's method. For which h does y_k go to 0? For which h does it never change sign? Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, stability, euler method, step size, stiff equations, error growth, differential equations, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: y_k = (1 − 5h)^k. It goes to 0 when |1 − 5h| < 1, so 0 < h < 0.4. It keeps its sign when 1 − 5h > 0, so h < 0.2.
