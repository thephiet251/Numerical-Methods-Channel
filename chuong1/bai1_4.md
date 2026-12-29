# Lesson 1.4: YouTube text

## Title

Fixed-point iteration: which form x = g(x) works? | Numerical Methods 1.4

## Description

Write 5x³ − 20x + 3 = 0 as x = g(x) in three ways. Only one of them works. Watch one form explode to −7·10³⁴ and another run to the wrong root, see on the cobweb why a steep curve throws you out, test the derivative, and compute the steps on a calculator. Then a second example, x = 1/(1 + x²), where the largest slope q is reached inside the interval, not at an end, and the iteration converges for every starting point.

0:00 The problem
0:11 Three forms
1:05 Divergence: a steep curve
1:43 Convergence: a flat curve
1:53 The test
2:23 Compute with Ans
2:42 Where is the largest slope?
3:05 Look inside: g″(x) = 0
3:32 Conclusion
3:51 Any starting point works
4:07 Remember

Practice: x³ − x − 1 = 0 on [1, 2]. Which form works: x = x³ − 1 or x = ∛(x + 1)? From x₀ = 1.5, compute x₄. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, fixed point iteration, contraction, cobweb diagram, convergence, nonlinear equations, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: For x³ − 1 the derivative 3x² is at least 3, so it fails. For ∛(x + 1), |g'| ≤ 1/(3∛4) ≤ 0.211. x₁ = 1.357209, x₂ = 1.330861, x₃ = 1.325884, x₄ = 1.324939.
