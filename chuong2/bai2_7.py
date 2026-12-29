import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.7", ten="Jacobi iteration, with the error after each step",
    bia=("Jacobi", "iteration", "stop at the right time", r"X^{(m)} = T X^{(m-1)} + C"),
    mo_ta="Solve a 3×3 system without elimination: solve each equation for its own unknown and repeat. Check diagonal dominance, use a pocket calculator with CALC, stop when the a posteriori estimate is below 10⁻³, and avoid breaking that promise when you round the answer.",
    luyen="8x₁ + x₂ − x₃ = 8, x₁ − 7x₂ + 2x₃ = −4, 2x₁ + x₂ + 9x₃ = 12. From X⁽⁰⁾ = 0, compute X⁽³⁾ and bound its error.",
    dap_an="q = 3/7. X⁽¹⁾ = (1, 0.571429, 1.333333), X⁽²⁾ = (1.095238, 1.095238, 1.047619), X⁽³⁾ = (0.994048, 1.027211, 0.968254). Largest change 0.101190, so the error is at most 0.75 × 0.101190 ≤ 0.076.",
    the="jacobi method, iterative methods, diagonal dominance, a posteriori error, linear systems")

A, B = np.array([[10, -1, 2], [-1, 11, -1], [2, -1, 10.0]]), np.array([6, 22, -10.0])


def jacobi(A, B, n, x=None):
    d, r = np.diag(A), A - np.diag(np.diag(A))
    X = [np.zeros(len(B)) if x is None else np.array(x, float)]
    for _ in range(n):
        X.append((B - r @ X[-1]) / d)
    return X


X = jacobi(A, B, 6)
S = lambda m: 3 / 7 * abs(X[m] - X[m - 1]).max()
assert S(5) > 1e-3 > S(6)
_Y = jacobi(np.array([[8, 1, -1], [1, -7, 2], [2, 1, 9.0]]), np.array([8, -4, 12.0]), 3)
assert np.allclose(_Y[3], [0.994048, 1.027211, 0.968254], atol=1e-6) and abs(abs(_Y[3] - _Y[2]).max() - .10119) < 1e-5


class Bai2_7(Bai):
    def construct(self):
        self.mo("Jacobi iteration", [he("10x_1 & - x_2 & + 2x_3 & = 6", "-x_1 & + 11x_2 & - x_3 & = 22", "2x_1 & - x_2 & + 10x_3 & = -10"), r"\text{error} \le 10^{-3}"],
                "For three unknowns, elimination is fine. For a million, we need something cheaper. Jacobi's idea is simple: guess, improve, and repeat.")
        self.bang_rong(co=54)
        self.canh("First check that it will converge. ^In each row, compare the diagonal with the sum of the others. ^10 beats 3, 11 beats 2, and 10 beats 3. ^The matrix is diagonally dominant, so any starting guess works.",
                  None, None, r"10 > 1+2,\qquad 11 > 1+1,\qquad 10 > 2+1", (r"\text{diagonally dominant} \Rightarrow \text{converges}", LUC), td="Check the diagonal")
        self.canh("Now solve each equation for its own unknown. ^The first for {x₁|x one}, ^the second for {x₂|x two}, ^the third for {x₃|x three}.",
                  None, r"~x_1 = \tfrac{1}{10}(6 + x_2 - 2x_3)", r"x_2 = \tfrac{1}{11}(22 + x_1 + x_3)", r"x_3 = \tfrac{1}{10}(-10 - 2x_1 + x_2)", td="Solve for the diagonal")
        self.canh("The new values are the old ones, multiplied by a matrix T, plus constants. The number q is the infinity norm of T: its largest row sum. ^One tenth plus two tenths is 0.3. If you must round q, round it up. ^Then the a posteriori estimate says: the error is at most three sevenths of the last change.",
                  (r"q = \|T\|_\infty = \max\left(0.3,\ \tfrac{2}{11},\ 0.3\right) = 0.3 \quad(\text{round } q \text{ up})", CAM), (r"\text{a posteriori: error} \le \frac{q}{1-q}\,\Delta_m = \frac37\,\Delta_m", XANH), nghi=0.8)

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
                  FadeIn(k1[0][:6]), FadeIn(k1[0][6:]), [FadeIn(t[0]), FadeIn(t[1][0]), FadeIn(t[1][1])], FadeIn(t[1][2]), FadeIn(t[1][3]), FadeIn(MathTex(r"\text{one step: } 5 \times \boxed{=}", font_size=50, color=CAM).move_to([-6.1, -3.0, 0], aligned_edge=LEFT)), FadeIn(t[2]), [FadeIn(t[3]), FadeIn(t[4])], td="Press CALC, then = = =", nghi=0.9)

        self.het_hinh()
        rows = [["0", "0", "0", "0", ""]] + [[str(m), *(f"{v:.6f}" for v in X[m]), (f"{np.ceil(S(m) * 1e6) / 1e6:.6f}", LUC if m == 6 else (DO if m == 5 else MUC))] for m in range(1, 7)]
        t = self.bang_so(["m", "x_1", "x_2", "x_3", r"\tfrac37\Delta_m"], rows, (0.9, 2.5, 2.5, 2.6, 2.4), x=-5.5, co=46, cao=0.72)
        self.canh("Start from zero. ^The first step is just the right side, divided. ^Then the values begin to settle, ^near 1, 2 and −1. ^After step 5, the error bound is still 0.0022. ^After step 6, it is below 0.001. Stop.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2]), [FadeIn(t[3]), FadeIn(t[4])], FadeIn(t[5]), FadeIn(t[6]), FadeIn(t[7]), td="Iterate", nghi=0.9)

        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("Now write the answer. Be careful. ^The bound is 0.00056. ^If you round to three decimals, you may add another 0.0005. ^Together that is more than 0.001. The promise is broken. ^Keep four decimals. Then the total stays below 0.001.",
                  None, r"\text{method: } 0.00056", (r"3 \text{ decimals: } 0.00056 + 0.0005 > 0.001", DO), None, (r"4 \text{ decimals: } 0.00056 + 0.00005 < 0.001", LUC), td="Rounding the answer", nghi=0.8)
        self.canh("^So this is our answer.", (r"X \approx (1.0002,\ 1.9999,\ -0.9997)" if f"{X[6][1]:.4f}" == "1.9999" else r"X \approx (%.4f,\ %.4f,\ %.4f)" % tuple(X[6]), LUC), nghi=0.8)
        self.nho([r"|a_{ii}| > \text{sum of the others}", r"\text{a posteriori: error} \le \frac{q}{1-q}\,\Delta_m", "#Keep one more decimal than the tolerance."],
                 "To recap. ^Check the diagonal. ^Stop when the a posteriori estimate is small enough. ^And keep one more decimal than the tolerance asks for.")
        self.luyen([he("8x_1 & + x_2 & - x_3 & = 8", "x_1 & - 7x_2 & + 2x_3 & = -4", "2x_1 & + x_2 & + 9x_3 & = 12")], "From zero, do three steps and bound the error.", "Your turn. Start from zero, do three steps, and bound the error.")
