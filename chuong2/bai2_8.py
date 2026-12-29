import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.8", ten="Jacobi iteration, with the error after each step",
    bia=("Jacobi", "iteration", "stop at the right time", r"X^{(m)} = T X^{(m-1)} + C"),
    mo_ta="Solve a 3×3 system without elimination: solve each equation for its own unknown and repeat. Check diagonal dominance, use the calculator, stop when the error is below 10⁻³, and avoid breaking that promise when you round the answer.",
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


class Bai2_8(Bai):
    def construct(self):
        self.mo("Jacobi iteration", [he("10x_1 & - x_2 & + 2x_3 & = 6", "-x_1 & + 11x_2 & - x_3 & = 22", "2x_1 & - x_2 & + 10x_3 & = -10"), r"\text{error} \le 10^{-3}"],
                "For three unknowns, elimination is fine. For a million, we need something cheaper. Jacobi's idea is simple: guess, improve, and repeat.")
        self.bang_rong(co=54)
        self.canh("First check that it will converge. ^In each row, compare the diagonal with the sum of the others. ^10 beats 3, 11 beats 2, and 10 beats 3. ^The matrix is diagonally dominant, so any starting guess works.",
                  None, None, r"10 > 1+2,\qquad 11 > 1+1,\qquad 10 > 2+1", (r"\text{diagonally dominant} \Rightarrow \text{converges}", LUC), td="Check the diagonal")
        self.canh("Now solve each equation for its own unknown. ^The first for {x₁|x one}, ^the second for {x₂|x two}, ^the third for {x₃|x three}.",
                  None, r"~x_1 = \tfrac{1}{10}(6 + x_2 - 2x_3)", r"x_2 = \tfrac{1}{11}(22 + x_1 + x_3)", r"x_3 = \tfrac{1}{10}(-10 - 2x_1 + x_2)", td="Solve for the diagonal")
        self.canh("The number q is the largest sum of the other coefficients, after dividing. ^One tenth plus two tenths is 0.3. ^So the error is at most three sevenths of the last change.",
                  None, (r"q = \max\left(0.3,\ \tfrac{2}{11},\ 0.3\right) = 0.3", CAM), (r"\text{error} \le \frac{q}{1-q}\,\Delta_m = \frac37\,\Delta_m", XANH), nghi=0.8)
        self.canh("On the calculator, compute the new values from the old ones. ^Store them in new letters first, ^and only then replace the old ones. ^Then press equals again and again.",
                  None, r"~X = (6+B-2C)\div 10 :\; Y = (22+A+C)\div 11 :", r"C = (-10-2A+B)\div 10 :\; A = X :\; B = Y", (r"\text{start: } A = B = C = 0", CAM), td="On a calculator", nghi=0.8)

        self.het_hinh()
        rows = [["0", "0", "0", "0", ""]] + [[str(m), *(f"{v:.6f}" for v in X[m]), (f"{S(m):.6f}", LUC if m == 6 else (DO if m == 5 else MUC))] for m in range(1, 7)]
        t = self.bang_so(["m", "x_1", "x_2", "x_3", r"\tfrac37\Delta_m"], rows, (0.9, 2.5, 2.5, 2.6, 2.4), x=-5.5, co=46, cao=0.72)
        self.canh("Start from zero. ^The first step is just the right side, divided. ^Then the values begin to settle, ^near 1, 2 and −1. ^After step 5, the bound is still 0.0022. ^After step 6, it is below 0.001. Stop.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2]), [FadeIn(t[3]), FadeIn(t[4])], FadeIn(t[5]), FadeIn(t[6]), FadeIn(t[7]), td="Iterate", nghi=0.9)

        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("Now write the answer. Be careful. ^The bound is 0.00056. ^If you round to three decimals, you may add another 0.0005. ^Together that is more than 0.001. The promise is broken. ^Keep four decimals. Then the total stays below 0.001.",
                  None, r"\text{method: } 0.00056", (r"3 \text{ decimals: } 0.00056 + 0.0005 > 0.001", DO), None, (r"4 \text{ decimals: } 0.00056 + 0.00005 < 0.001", LUC), td="Rounding the answer", nghi=0.8)
        self.canh("^So this is our answer.", (r"X \approx (1.0002,\ 1.9999,\ -0.9997)" if f"{X[6][1]:.4f}" == "1.9999" else r"X \approx (%.4f,\ %.4f,\ %.4f)" % tuple(X[6]), LUC), nghi=0.8)
        self.nho([r"|a_{ii}| > \text{sum of the others}", r"\text{error} \le \frac{q}{1-q}\,\Delta_m", "#Keep one more decimal than the tolerance."],
                 "To recap. ^Check the diagonal. ^Stop when this bound is small enough. ^And keep one more decimal than the tolerance asks for.")
        self.luyen([he("8x_1 & + x_2 & - x_3 & = 8", "x_1 & - 7x_2 & + 2x_3 & = -4", "2x_1 & + x_2 & + 9x_3 & = 12")], "From zero, do three steps and bound the error.", "Your turn. Start from zero, do three steps, and bound the error.")
