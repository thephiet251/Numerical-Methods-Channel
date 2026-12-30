import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.7", ten="Jacobi iteration, with the error after each step",
    bia=("Jacobi", "iteration", "stop at the right time", r"X^{(m)} = T X^{(m-1)} + C"),
    mo_ta="Solve a 3×3 system without elimination: solve each equation for its own unknown and repeat. Find q with the ∞-norm and the 1-norm, predict the number of steps with the a priori estimate, use a pocket calculator with CALC, and stop with the a posteriori estimate.",
    luyen="8x₁ + x₂ − x₃ = 8, x₁ − 7x₂ + 2x₃ = −4, 2x₁ + x₂ + 9x₃ = 12. From X⁽⁰⁾ = 0, compute X⁽³⁾ and bound its error.",
    dap_an="q = 3/7. X⁽¹⁾ = (1, 0.571429, 1.333333), X⁽²⁾ = (1.095238, 1.095238, 1.047619), X⁽³⁾ = (0.994048, 1.027211, 0.968254). Largest change 0.101190, so the error is at most 0.75 × 0.101190 ≤ 0.076.",
    the="jacobi method, infinity norm, one norm, a priori error, iterative methods, diagonal dominance, a posteriori error, linear systems")

A, B = np.array([[10, -1, 2], [-1, 11, -1], [2, -1, 10.0]]), np.array([6, 22, -10.0])


def jacobi(A, B, n, x=None):
    d, r = np.diag(A), A - np.diag(np.diag(A))
    X = [np.zeros(len(B)) if x is None else np.array(x, float)]
    for _ in range(n):
        X.append((B - r @ X[-1]) / d)
    return X


X = jacobi(A, B, 7)
S = lambda m: 3 / 7 * abs(X[m] - X[m - 1]).max()          # a posteriori, chuẩn vô cùng
S1 = lambda m: 0.291 / 0.709 * abs(X[m] - X[m - 1]).sum()  # a posteriori, chuẩn 1, q làm tròn lên
assert S(5) > 1e-3 > S(6) and S1(6) > 1e-3 > S1(7)
T = np.eye(3) - A / np.diag(A)[:, None]
assert abs(np.linalg.norm(T, np.inf) - 0.3) < 1e-12 and 0.29 < np.linalg.norm(T, 1) < 0.291 and np.allclose(X[1], [0.6, 2, -1])
SB = lambda q, d: np.log(1e-3 * (1 - q) / d) / np.log(q)   # số bước a priori
assert 6.60 < SB(0.3, 2) < 6.61 and 6.91 < SB(0.291, 3.6) < 6.92
_Y = jacobi(np.array([[8, 1, -1], [1, -7, 2], [2, 1, 9.0]]), np.array([8, -4, 12.0]), 3)
assert np.allclose(_Y[3], [0.994048, 1.027211, 0.968254], atol=1e-6) and abs(abs(_Y[3] - _Y[2]).max() - .10119) < 1e-5


class Bai2_7(Bai):
    def construct(self):
        self.mo("Jacobi iteration", [he("10x_1 & - x_2 & + 2x_3 & = 6", "-x_1 & + 11x_2 & - x_3 & = 22", "2x_1 & - x_2 & + 10x_3 & = -10"), r"\text{error in the } \infty\text{-norm} \le 10^{-3}"],
                "For three unknowns, elimination is fine. For a million, we need something cheaper. Jacobi's idea is simple: guess, improve, and repeat.")
        self.bang_rong(co=54)
        self.canh("First check that it will converge. ^In each row, compare the diagonal with the sum of the others. ^10 beats 3, 11 beats 2, and 10 beats 3. ^The matrix is diagonally dominant, so any starting guess works.",
                  None, None, r"10 > 1+2,\qquad 11 > 1+1,\qquad 10 > 2+1", (r"\text{diagonally dominant} \Rightarrow \text{converges}", LUC), td="Check the diagonal")
        self.canh("Now solve each equation for its own unknown. ^The first for {x₁|x one}, ^the second for {x₂|x two}, ^the third for {x₃|x three}.",
                  None, r"~x_1 = \tfrac{1}{10}(6 + x_2 - 2x_3)", r"x_2 = \tfrac{1}{11}(22 + x_1 + x_3)", r"x_3 = \tfrac{1}{10}(-10 - 2x_1 + x_2)", td="Solve for the diagonal")
        # Ma trận lặp và hai chuẩn
        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("Write this with matrices. ^The new X is T times the old X, plus C. ^T holds the coefficients. Its diagonal is zero. ^And C is the right side, divided by the diagonal.",
                  None, (r"X^{(m)} = T\,X^{(m-1)} + C", XANH), r"T = \begin{bmatrix}0 & \frac1{10} & -\frac2{10}\\[5pt] \frac1{11} & 0 & \frac1{11}\\[5pt] -\frac2{10} & \frac1{10} & 0\end{bmatrix}", r"C = \left(0.6,\ 2,\ -1\right) = X^{(1)}\ \text{ from } X^{(0)} = 0", td="The matrix T", nghi=0.7)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("The method converges when a norm of T is below 1. We call that norm q. There are two easy norms. ^The infinity norm takes the rows. The largest row sum is 0.3. ^The one norm takes the columns. The largest column sum is 16 over 55. ^Round q up: 0.291. ^Both are below 1, so Jacobi converges from any starting point.",
                  (r"~\text{rows: } \|T\|_\infty = \max\left(0.3,\ \tfrac2{11},\ 0.3\right) = 0.3", CAM), (r"\text{columns: } \|T\|_1 = \max\left(\tfrac{16}{55},\ 0.2,\ \tfrac{16}{55}\right) = 0.2909\ldots", XANH), (r"\text{round } q \text{ up: } \|T\|_1 \le 0.291", XANH), (r"q < 1 \;\Rightarrow\; \text{converges from any } X^{(0)}", LUC), td="Two norms of T", nghi=0.8)

        # Hai công thức sai số
        self.play(*self.xoa(), run_time=0.4)
        self.canh("There are also two error estimates. ^The a priori estimate uses only the first step. It tells you the number of steps before you start. ^The a posteriori estimate uses the last change. You check it after every step. ^Both work with either norm, but use the same norm everywhere: for T, and for the vectors.",
                  (r"~\text{a priori: } \|X^{(m)} - \bar X\| \le \frac{q^m}{1-q}\,\|X^{(1)} - X^{(0)}\|", XANH), (r"\text{a posteriori: } \|X^{(m)} - \bar X\| \le \frac{q}{1-q}\,\|X^{(m)} - X^{(m-1)}\|", CAM), (r"\text{same norm for } T \text{ and for the vectors}", MUC), td="Two error estimates", nghi=0.9)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("First, the a priori estimate. ^In the infinity norm, the first step has size 2. ^We need m at least 6.61, so 7 steps. ^In the one norm, the first step has size 0.6 plus 2 plus 1, which is 3.6. ^Now m is at least 6.92. That is also 7 steps.",
                  None, r"~\|\cdot\|_\infty:\quad \|X^{(1)} - X^{(0)}\|_\infty = 2", (r"\frac{0.3^m}{0.7}\cdot 2 \le 10^{-3} \;\Rightarrow\; m \ge 6.61 \;\Rightarrow\; m = 7", CAM), r"\|\cdot\|_1:\quad \|X^{(1)} - X^{(0)}\|_1 = 3.6", (r"\frac{0.291^m}{0.709}\cdot 3.6 \le 10^{-3} \;\Rightarrow\; m \ge 6.92 \;\Rightarrow\; m = 7", XANH), td="A priori: how many steps?", nghi=0.9)

        # Bấm máy: lệnh và giá trị đều xếp theo cột
        self.het_hinh()
        hang = lambda y, a, b, mau: VGroup(*[MathTex(t, font_size=50, color=mau).move_to([x, y, 0], aligned_edge=LEFT) for t, x in ((a, -6.1), (b, 1.6))])
        self.canh("Now the pocket calculator. Type these commands in one line, separated by colons. ^X is the new {x₁|x one}, ^Y is the new {x₂|x two}, ^and C is the new {x₃|x three}. All three use only the old values. ^Then A and B get their new values, ready for the next step. ^The letters, the colons and these equals signs are typed with the ALPHA key.",
                  FadeIn(hang(2.1, r"X = (6 + B - 2C) \div 10\;:", r"\text{new } x_1", XANH)), FadeIn(hang(1.15, r"Y = (22 + A + C) \div 11\;:", r"\text{new } x_2", XANH)), FadeIn(hang(0.2, r"C = (-10 - 2A + B) \div 10\;:", r"\text{new } x_3", XANH)),
                  FadeIn(hang(-0.75, r"A = X \;:\; B = Y", r"\text{ready for the next step}", MUC)), FadeIn(hang(-2.0, r"\boxed{\text{ALPHA}}", r"\text{for letters},\; :\; \text{ and } =", NHAT)), td="Calculator: type one line", nghi=0.8)
        self.het_hinh()
        so = lambda v: (lambda u: "0" if u in ("-0", "") else u)(f"{v:.6f}".rstrip("0").rstrip("."))
        k1 = MathTex(r"\boxed{\text{CALC}}\qquad A?\;\;0\;\boxed{=}\qquad B?\;\;0\;\boxed{=}\qquad C?\;\;0\;\boxed{=}", font_size=52).move_to([-6.1, 2.25, 0], aligned_edge=LEFT)
        t = self.bang_so(["m", "X = x_1", "Y = x_2", "C = x_3"], [[str(m), (so(X[m][0]), XANH), (so(X[m][1]), XANH), (so(X[m][2]), XANH)] for m in (1, 2, 3)] + [[r"\vdots"] * 4], (1.2, 3.4, 3.4, 3.6), x=-6.1, y=1.1, co=52, cao=0.82)
        for c in (1, 2, 3):
            for h in t[1:3]:
                h[c].align_to(t[3][c], LEFT)
        self.canh("Press CALC, ^and enter zero for A, B and C. If it asks for X or Y, just press equals. ^Now press equals, and read the values one by one: 0.6, ^2, ^and −1. ^Two more presses update A and B. So one step is five presses. ^Next: 1, 1.963636, −0.92. ^And so on.",
                  FadeIn(k1[0][:8]), FadeIn(k1[0][8:]), [FadeIn(t[0]), FadeIn(t[1][0]), FadeIn(t[1][1])], FadeIn(t[1][2]), FadeIn(t[1][3]), FadeIn(MathTex(r"\text{one step: } 5 \times \boxed{=}", font_size=50, color=CAM).move_to([-6.1, -3.0, 0], aligned_edge=LEFT)), FadeIn(t[2]), [FadeIn(t[3]), FadeIn(t[4])], td="Press CALC, then = = =", nghi=0.9)

        self.het_hinh()
        tren = lambda v: f"{np.ceil(v * 1e6) / 1e6:.6f}"
        rows = [["0", "0", "0", "0", "", ""]] + [[str(m), *(f"{v:.6f}" for v in X[m]), (tren(S(m)), LUC if m >= 6 else MUC), (tren(S1(m)), LUC if m >= 7 else MUC)] for m in range(1, 8)]
        t = self.bang_so(["m", "x_1", "x_2", "x_3", (r"\tfrac{0.3}{0.7}\|\Delta X\|_\infty", CAM), (r"\tfrac{0.291}{0.709}\|\Delta X\|_1", XANH)], rows, (0.8, 2.1, 2.1, 2.3, 2.6, 2.6), x=-6.25, co=42, cao=0.64)
        self.canh("Now the a posteriori estimates, one for each norm. {ΔX|Delta X} is the last change. ^Start from zero. ^The values settle near 1, 2 and −1. ^After step 6, the infinity norm estimate is below 0.001. In this norm, stop here. ^The one norm adds up all three errors, so it needs one more step. ^The a priori estimate said 7. The a posteriori estimate stops at 6, because it looks at what really happened.",
                  None, [FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2])], [FadeIn(t[k]) for k in (3, 4, 5, 6)], FadeIn(t[7]), FadeIn(t[8]), None, td="A posteriori: when to stop", nghi=0.9)

        dap = "(" + r",\ ".join(f"{v:.4f}" for v in X[6]) + ")"
        self.canh("^In the infinity norm, this is our answer after 6 steps.", FadeIn(MathTex(r"X^{(6)} \approx " + dap, font_size=50, color=LUC).move_to([0, -3.5, 0])), nghi=1)
        self.nho([r"q = \|T\| < 1:\ \text{ rows } (\infty) \text{ or columns } (1)", r"\text{a priori: } \frac{q^m}{1-q}\,\|X^{(1)} - X^{(0)}\|", r"\text{a posteriori: } \frac{q}{1-q}\,\|X^{(m)} - X^{(m-1)}\|", "#Use the same norm everywhere."],
                 "To recap. ^Find q, the norm of T, by rows or by columns. ^The a priori estimate gives the number of steps before you start. ^The a posteriori estimate tells you when to stop. ^And use the same norm everywhere.")
        self.luyen([he("8x_1 & + x_2 & - x_3 & = 8", "x_1 & - 7x_2 & + 2x_3 & = -4", "2x_1 & + x_2 & + 9x_3 & = 12")], "From zero, do three steps and bound the error.", "Your turn. Start from zero, do three steps, and bound the error.")
