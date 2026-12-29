# Lesson 2.6: YouTube text

## Title

Condition number: a 0.05% change, a 100% error | Numerical Methods 2.6

## Description

Two systems differ by 0.001 on the right side, and their solutions are completely different. See why in a picture, measure it with the condition number, learn why k is rounded up, and use a simple rule to tell how many digits rounding will cost you.

0:00 The problem
0:24 Nearly parallel lines
0:47 The condition number
1:11 A good matrix
1:21 Round k up
2:00 Rounding: how many digits are lost?
2:23 Looks can deceive
2:38 Remember

Practice: A = [3 1; 1 2], B = (4, 3), and each entry of B has an error of at most 0.03. Bound the relative error of X in the ∞-norm. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, condition number, ill conditioned system, stability, relative error, hilbert matrix, rounding error, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: k∞(A) = 4 × 4/5 = 3.2 and 0.03/4 = 0.0075, so the relative error is at most 0.024, that is 2.4%.
