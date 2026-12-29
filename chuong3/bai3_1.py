import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.1", ten="Lagrange interpolation through three points",
    bia=("Lagrange", "interpolation", "three points, one parabola", r"P(x)=\sum y_k L_k(x)"),
    mo_ta="Find the parabola through (−1, 4), (1, 2) and (2, 7) without solving a system. Build the three Lagrange pieces, combine them, check the answer, and see why rounding the fractions makes the curve miss its own points.",
    luyen="Find the parabola through (0, 2), (1, 3), (3, 11), then compute y(2).",
    dap_an="P(x) = x² + 2, so y(2) = 6.",
    the="lagrange interpolation, interpolating polynomial, basis polynomials, parabola through three points")

P = lambda x: 2 * x * x - x + 1
assert [P(-1), P(1), P(2), P(1.5)] == [4, 2, 7, 4]
R = lambda x: 2 * x * x - 1.01 * x + 1.01


class Bai3_1(Bai):
    def construct(self):
        self.mo("Three points, one parabola", [r"\begin{array}{c|ccc} x & -1 & 1 & 2\\ \hline y & 4 & 2 & 7\end{array}", r"y(1.5) = \,?"],
                "We only know a function at three points. What is its value at 1.5? Let's find the parabola through the points, and read the value there.")
        self.bang()
        D = DoThi((-1.8, 2.5), (-0.4, 8), so=(-1, 1, 2))
        pt = [D.diem(a, b) for a, b in ((-1, 4), (1, 2), (2, 7))]
        self.canh("Here are the points. ^Exactly one parabola passes through all three. ^You could solve three equations for its coefficients. Lagrange found a way with no system at all.",
                  [FadeIn(D.hinh), *[FadeIn(p) for p in pt]], Create(D.cong(P)), None, td="One curve only", nghi=0.7)
        L = [lambda x: (x - 1) * (x - 2) / 6, lambda x: -(x + 1) * (x - 2) / 2, lambda x: (x * x - 1) / 3]
        self.het_hinh()
        self.bang()
        D = DoThi((-1.8, 2.5), (-0.8, 2), so=(-1, 1, 2))
        self.canh("The trick is a special parabola for each point. ^This one is 1 at the first point, and 0 at the other two. ^To be 0 at 1 and 2, it needs these factors. ^To be 1 at −1, divide by the value there: −2 times −3. That is 6.",
                  FadeIn(D.hinh), [Create(D.cong(L[0])), FadeIn(D.diem(-1, 1)), FadeIn(D.diem(1, 0, MUC)), FadeIn(D.diem(2, 0, MUC))],
                  r"(x-1)(x-2)", (r"L_0(x) = \frac{(x-1)(x-2)}{(-1-1)(-1-2)}", XANH), td="A switch for each point", nghi=0.7)
        self.canh("In short, one sixth of this. ^The same idea works for the point 1. ^And for the point 2.",
                  (r"L_0 = \tfrac16\,(x^2-3x+2)", XANH), (r"L_1 = -\tfrac12\,(x^2-x-2)", CAM), (r"L_2 = \tfrac13\,(x^2-1)", LUC), nghi=0.8)

        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("Now multiply each piece by its y value, and add. ^4, 2 and 7. ^For x squared: two thirds, minus 1, plus seven thirds, gives 2. ^For x: −2 plus 1, gives −1. ^The constant is 1.",
                  r"P(x) = 4L_0 + 2L_1 + 7L_2", r"= \tfrac23(x^2-3x+2) - (x^2-x-2) + \tfrac73(x^2-1)", r"x^2:\ \tfrac23 - 1 + \tfrac73 = 2", r"x:\ -2 + 1 = -1", (r"P(x) = 2x^2 - x + 1", LUC), td="Combine", nghi=0.7)
        self.canh("Always check at the points. ^They give 4, 2 and 7. ^And at 1.5, we get 4.",
                  "~" + r"P(x) = 2x^2 - x + 1", r"P(-1) = 4,\quad P(1) = 2,\quad P(2) = 7", (r"y(1.5) \approx 4.5 - 1.5 + 1 = 4", LUC), nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("What if you round the fractions too early? ^Write 0.67 and 2.33 instead of two thirds and seven thirds. ^The parabola becomes this. ^At −1, it gives 4.02 instead of 4. The curve misses its own point. ^So keep the fractions until the end.",
                  None, r"\tfrac23 \to 0.67,\qquad \tfrac73 \to 2.33", (r"2x^2 - 1.01x + 1.01", DO), (r"P(-1) = 4.02 \ne 4", DO), "#Keep the fractions until the end.", td="Rounding: keep the fractions", nghi=0.8)
        assert abs(R(-1) - 4.02) < 1e-9
        self.canh("Here is a quick test for the pieces. ^At any x, they add up to exactly 1. ^At 1.5 the decimals are −0.0417, 0.6250 and 0.4167. ^Their sum is 1, so no digit was lost.",
                  None, "~" + r"L_0 + L_1 + L_2 = 1", r"-0.0417 + 0.6250 + 0.4167 = 1.0000", None, nghi=0.8)
        self.nho([r"L_k = 1 \text{ at } x_k,\quad 0 \text{ at the others}", r"P(x) = y_0L_0 + y_1L_1 + y_2L_2", "#Keep fractions, then check at the points."],
                 "To recap. ^Each piece is 1 at its own point, and 0 at the others. ^Multiply by the y values and add. ^Keep the fractions, and check the result at the points.")
        self.luyen([r"\begin{array}{c|ccc} x & 0 & 1 & 3\\ \hline y & 2 & 3 & 11\end{array}"], "Find the parabola, then compute y(2).", "Your turn. Find the parabola through these three points, then compute y at 2.")
