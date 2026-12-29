import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.9", ten="Jacobi diverges? Swap the equations",
    bia=("Jacobi", "diverges?", "swap the equations", r"\|T\|_\infty < 1"),
    mo_ta="The same two equations, written in a different order: one order explodes, the other converges. Learn to spot the right order in seconds, and see how a diverging iteration also blows up every rounding error.",
    luyen="2x₁ + 7x₂ = 9, 6x₁ − x₂ = 5. Put the equations in the right order, then compute X⁽³⁾ from zero.",
    dap_an="Swap: x₁ = (5 + x₂)/6, x₂ = (9 − 2x₁)/7. X⁽¹⁾ = (0.833333, 1.285714), X⁽²⁾ = (1.047619, 1.047619), X⁽³⁾ = (1.007937, 0.986395). Exact: (1, 1).",
    the="jacobi method, divergence, diagonal dominance, reorder equations, iterative methods")

V = [np.zeros(3)]
for _ in range(3):
    a, b, c = V[-1]
    V.append(np.array([(7 - b + c) / 4, (12 - a + c) / 5, (-7 - a + b) / 6]))
P = [(0, 0)]
for _ in range(4):
    a, b = P[-1]
    P.append((3 - 2 * b, 4 - 3 * a))
E = [(1.001, 1.001)]
for _ in range(10):
    a, b = E[-1]
    E.append((3 - 2 * b, 4 - 3 * a))
assert abs(E[2][0] - 1.006) < 1e-9 and abs(E[10][0] - 1 - 7.776) < 1e-9
print(V[3], P)


class Bai2_9(Bai):
    def construct(self):
        self.mo("The order matters", [he("x_1 & + 2x_2 & = 3", "3x_1 & + x_2 & = 4")], "The solution of this system is 1, 1. Let's try Jacobi on it, and see what happens.")
        self.bang_rong()
        self.canh("Solve the first equation for {x₁|x one}, and the second for {x₂|x two}.", r"x_1 = 3 - 2x_2,\qquad x_2 = 4 - 3x_1", td="Just iterate")
        t = self.bang_so(["m", "0", "1", "2", "3", "4"], [["x_1", *((f"{a}", DO if abs(a) > 5 else MUC) for a, _ in P)], ["x_2", *((f"{b}", DO if abs(b) > 5 else MUC) for _, b in P)]], (1.4, 1.8, 1.8, 1.8, 1.8, 1.8), y=0.4, co=54, cao=0.95)
        cot_ = lambda j: [FadeIn(VGroup(t[1][j], t[2][j]))]
        self.canh("From zero: ^3 and 4. ^Then −5 and −5. ^Then 13 and 19. ^Then −35. ^It jumps away, further each time. This is divergence.",
                  [FadeIn(t[0]), FadeIn(t[1][0]), FadeIn(t[2][0]), *cot_(1)], cot_(2), cot_(3), cot_(4), cot_(5), None, nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("Why? ^Look at the coefficients: 2 and 3. ^Each step multiplies the error by 2, and then by 3. ^The diagonal is too weak: 1 against 2, and 1 against 3.",
                  None, r"T = " + mt("0 -2; -3 0") + r",\qquad \|T\|_\infty = 3 > 1", None, (r"1 < 2,\qquad 1 < 3", DO), td="Why?")
        self.canh("Now swap the two equations. ^3 beats 1, and 2 beats 1. ^Same system, same solution, but now it converges.",
                  "~" + he("3x_1 & + x_2 & = 4", "x_1 & + 2x_2 & = 3"), (r"3 > 1,\qquad 2 > 1", LUC), (r"q = \max\left(\tfrac13,\ \tfrac12\right) = \tfrac12", LUC), td="Swap", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("With three equations, look for the largest number in each row. ^Here they are 5, 4 and 6. ^Each one should stand on the diagonal. ^So swap the first two rows. ^Now every diagonal wins, and q is one half.",
                  he("x_1 & + 5x_2 & - x_3 & = 12", "4x_1 & + x_2 & - x_3 & = 7", "x_1 & - x_2 & + 6x_3 & = -7"), None, None, (he("4x_1 & + x_2 & - x_3 & = 7", "x_1 & + 5x_2 & - x_3 & = 12", "x_1 & - x_2 & + 6x_3 & = -7"), LUC), (r"q = \max\left(\tfrac24,\ \tfrac25,\ \tfrac26\right) = 0.5", LUC), td="Find the right order", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["m", "x_1", "x_2", "x_3", r"\Delta_m"], [["0", "0", "0", "0", ""]] + [[str(m), *(f"{v:.6f}" for v in V[m]), f"{abs(V[m] - V[m - 1]).max():.6f}"] for m in (1, 2, 3)], (0.9, 2.5, 2.5, 2.6, 2.4), x=-5.5, co=50, cao=0.95)
        self.canh("Three steps from zero. ^The values move toward 1, 2 and −1. ^With q one half, the error is at most the last change: 0.2.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(r) for r in t[2:]], None, td="Three steps", nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("One more reason to avoid the wrong order. ^Suppose you start almost at the solution, with a rounding error of 0.001. ^After two steps, the error is 0.006. ^After ten steps, it is more than 7. ^A diverging iteration blows up every rounding error. A converging one makes it smaller.",
                  None, r"\text{start: } (1.001,\ 1.001)", r"m = 2:\quad (1.006,\ 1.006)", (r"m = 10:\quad (8.776,\ 8.776)", DO), None, td="Rounding: it grows, too", nghi=0.9)
        self.nho(["#Put the largest number of each row on the diagonal.", r"\|T\|_\infty < 1 \Rightarrow \text{converges}", r"\text{Divergence multiplies rounding errors.}"],
                 "To recap. ^Order the equations so that the largest numbers stand on the diagonal. ^Then the norm of T is below one. ^If it diverges, even rounding errors explode.")
        self.luyen([he("2x_1 & + 7x_2 & = 9", "6x_1 & - x_2 & = 5")], "Find the right order, then compute three steps from zero.", "Your turn. Find the right order, and compute three steps from zero.")
