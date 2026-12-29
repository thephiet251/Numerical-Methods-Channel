# Lesson 2.3: YouTube text

## Title

LU: one factorization, many right-hand sides | Numerical Methods 2.3

## Description

Factor a matrix once and solve two systems with it. Count the work you save, find the parameter for which Doolittle fails, and see where to go next: LU with pivoting.

0:00 The problem
0:10 Factor once
0:22 First system
0:41 The work
0:58 When does it fail?
1:08 When plain LU cannot be used
1:21 Note: this course skips that case
1:38 Remember

Practice: A = [1 2 1; 2 m 3; 1 3 4]. For which m does A = LU exist? Factor A for m = 5. Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, LU factorization, multiple right hand sides, doolittle, zero pivot, operation count, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: u₂₂ = m − 4, so m ≠ 4. For m = 5: L = [1 0 0; 2 1 0; 1 1 1], U = [1 2 1; 0 1 1; 0 0 2].
