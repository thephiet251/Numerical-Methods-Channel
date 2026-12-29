# Lesson 3.5: YouTube text

## Title

Interpolation error: how many nodes are enough? | Numerical Methods 3.5

## Description

Bound the error of an interpolating polynomial before you trust it. First e^0.25 from three nodes, then: how many nodes does sin x need for four correct decimals? And why the rounding of the table puts a floor under the error.

0:00 The problem
0:11 The error bound
0:29 Test: three nodes
1:03 Sine: which n?
1:33 Rounding: a second error
2:15 Remember

Practice: f(x) = e^(−x) on [0, 1], with |ω(x)| ≤ 1. How many nodes make the error less than 10⁻⁵? Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, interpolation error, error bound, number of nodes, rounding error, numerical methods, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: All derivatives are at most 1 in size, so the error is at most 1/(n+1)!. 1/8! = 2.5·10⁻⁵ is too big, 1/9! = 2.8·10⁻⁶ works: 9 nodes.
