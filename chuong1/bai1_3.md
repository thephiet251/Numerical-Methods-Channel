# Lesson 1.3: YouTube text

## Title

Bisection: find the root, and how many steps you need | Numerical Methods 1.3

## Description

Solve 5x³ − cos 3x = 0 on [0, 1] by bisection: record only signs, keep the fractions exact, and bound the error. Then turn the error formula around: how many steps guarantee an error below ε? Find n for ε = 10⁻⁶, solve x = tan x with error below 0.01, and see how careless rounding of the final answer can break the promise.

0:00 The problem
0:11 Halve and keep
0:35 Only the signs
0:57 The error
1:10 Rounding: up for the bound
1:55 How many steps?
2:14 Rounding: steps go up
2:38 x = tan x
2:56 f(x) = x − tan x, in radians
3:19 Rounding: the last step counts
3:49 Remember

Practice: ln x + x − 2 = 0 on [1, 2], error below 0.01. How many steps, and what is the answer? Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, bisection method, interval halving, number of iterations, tolerance, error bound, root finding, x = tan x, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: 1/2ⁿ⁺¹ < 0.01 gives 2ⁿ⁺¹ > 100, so n = 6. The midpoints lead to x₆ = 1.5546875 (exact root 1.557146).
