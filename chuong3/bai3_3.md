# Lesson 3.3: YouTube text

## Title

Newton's divided differences, and adding a point | Numerical Methods 3.3

## Description

Interpolate three points with Newton's divided differences, then add a fourth point without starting over. One new diagonal, one new term. And see how a rounded coefficient grows into a large error far from the nodes.

0:00 The problem
0:10 Divided differences
0:32 Newton's formula
0:50 Add a point
1:33 Rounding a coefficient
2:00 Remember

Practice: x = 0, 1, 2, 4 and y = 2, 3, 6, 18. Find y(3). Then add the point (5, 30), and find y(3) again. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, newton interpolation, divided differences, adding a data point, forward newton, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: N₃(x) = 2 + x + x(x − 1), so y(3) = 11 (the third difference is 0). With (5, 30) the new term is 0.05·x(x − 1)(x − 2)(x − 4), so y(3) = 10.7.
