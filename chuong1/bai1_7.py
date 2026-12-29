import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.7", ten="Newton's method: square roots, and 1/7 without dividing",
    bia=("√5 by hand,", "1/7 without ÷", "Newton's method", r"x_{n} = \tfrac12\left(x_{n-1}+\tfrac{5}{x_{n-1}}\right)"),
    mo_ta="Newton's method turns √5 into a few averages, and 1/7 into multiplications only. See the correct digits double at each step, learn when a calculator can show you nothing more, and check what a rounded middle step does.",
    luyen="Compute √10 with Newton's method on [3, 4], up to x₃, and bound the error.",
    dap_an="x₀ = 4, m = 6. x₁ = 3.25, x₂ = 3.163462, x₃ = 3.162278, with |x₃² − 10|/6 ≤ 2.4 × 10⁻⁷.",
    the="newton's method, square root, babylonian method, heron, reciprocal without division, quadratic convergence")

X = [3.0]
for _ in range(4):
    X.append((X[-1] + 5 / X[-1]) / 2)
Z = [2.3]
for _ in range(2):
    Z.append((Z[-1] + 5 / Z[-1]) / 2)
R = [0.1]
for _ in range(4):
    R.append(R[-1] * (2 - 7 * R[-1]))


class Bai1_7(Bai):
    def construct(self):
        self.mo("Square roots by averaging", [r"\sqrt5 = \;?", r"\frac17 = \;? \quad\text{without dividing}"],
                "How does a computer find a square root, or divide, when it can only add and multiply? Newton's method answers both.")
        self.bang()
        D = DoThi((1.9, 3.12), (-1.6, 4.8), so=(3,))
        f = lambda x: x * x - 5
        self.canh("The square root of 5 is a root of this equation. ^On the interval from 2 to 3, f goes up and bends up, so start at 3. ^Newton's formula ^simplifies to something very old: the average of x, and 5 over x.",
                  [r"x^2 - 5 = 0", FadeIn(D.hinh), Create(D.cong(f))], [r"x_0 = 3", FadeIn(D.diem(3, 4)), FadeIn(D.giong(3, 4)), Create(D.tiep_tuyen(f, lambda x: 2 * x, 3)), FadeIn(D.diem(X[1], 0, LUC)), FadeIn(D.nhan("x_1", X[1], 0, DOWN, LUC))],
                  r"x_n = x_{n-1} - \frac{x_{n-1}^2 - 5}{2x_{n-1}}", (r"x_n = \frac12\left(x_{n-1} + \frac{5}{x_{n-1}}\right)", XANH), td="Square root of 5", nghi=0.8)
        self.canh("It makes sense. ^If x is too big, then 5 over x is too small, ^and the average is much closer.", None, None, nghi=0.6)

        self.het_hinh()
        t = self.bang_so(["n", "x_n", r"\text{error} \le |x_n^2-5|/4"], [["0", "3", ""]] + [[str(n), (f"{X[n]:.9f}", MUC), e] for n, e in ((1, "0.12"), (2, r"2.3\times 10^{-3}"), (3, r"1.1\times 10^{-6}"), (4, r"2.7\times 10^{-13}"))], (1, 4, 4.2), x=-4.6, co=52, cao=0.88)
        for n, e in ((1, .12), (2, 2.3e-3), (3, 1.1e-6)):
            assert 0 < e - abs(X[n]**2 - 5) / 4 < 0.12 * e or n == 1
        self.canh("Compute from 3. ^2.333, ^2.238, ^2.236069. ^The smallest slope on the interval is 4, so the third error is below 1.1 × 10⁻⁶. ^One more step, and the error drops below one trillionth.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4]), None, FadeIn(t[5]), td="Compute", nghi=0.8)
        self.canh("The number of correct digits roughly doubles each time. ^Your calculator shows about ten digits. So after step 4, the display stops changing. ^That does not mean the answer is exact. It means that rounding hides the rest.",
                  None, FadeIn(chu("Same display twice = the limit of rounding", 36, CAM).move_to([0, -3.0, 0])), None, td="Rounding: the display stops", nghi=0.9)

        self.het_hinh()
        self.bang_rong()
        self.canh("And if you round a middle step? ^Use 2.3 instead of 2.3333. ^The next step gives 2.2369565, ^and the next, 2.2360682. ^Six correct decimals. Newton corrects early rounding by itself.",
                  r"x_1 = 2.3333\ldots \;\to\; 2.3", rf"x_2 = {Z[1]:.7f}", (rf"x_3 = {Z[2]:.7f}", LUC), (r"\sqrt5 = 2.2360680\ldots", XANH), td="Rounding a middle step", nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Now one seventh, without dividing. ^It is the root of one over x, minus 7. ^Put it into Newton's formula. ^All the fractions cancel. ^Only multiplication and subtraction are left.",
                  [r"\frac1x - 7 = 0"], r"x_n = x_{n-1} - \frac{\frac{1}{x_{n-1}} - 7}{-\frac{1}{x_{n-1}^2}}", (r"x_n = x_{n-1}\,(2 - 7x_{n-1})", XANH), None, td="1/7 without dividing", nghi=0.8)
        self.canh(f"Start from 0.1. ^0.1 times 1.3 is 0.13. ^Then 0.1417. ^Then 0.142848. ^And then 0.142857142, correct to one billionth.",
                  r"~x_0 = 0.1", r"x_1 = 0.1\,(2 - 0.7) = 0.13", r"x_2 = 0.13\,(2 - 0.91) = 0.1417", rf"x_3 = {R[3]:.8f}", (rf"x_4 = {int(R[4] * 1e9) / 1e9:.9f}\ldots", LUC), nghi=0.9)
        self.nho([r"\sqrt a:\;\; x_n = \tfrac12\left(x_{n-1} + \tfrac{a}{x_{n-1}}\right)", r"\tfrac1a:\;\; x_n = x_{n-1}(2 - a\,x_{n-1})", "#When the display stops, rounding hides the rest."],
                 "To recap. ^A square root is a repeated average. ^A reciprocal needs only multiplication. ^And when the display stops changing, you have reached the limit of rounding.")
        self.luyen([r"\sqrt{10} \quad\text{on } [3,4]"], "Compute x₃ and bound its error.", "Your turn. Compute the square root of ten, up to x₃, and bound the error.")
