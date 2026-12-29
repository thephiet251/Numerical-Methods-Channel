import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.3", ten="Bisection: halve the interval, five times",
    bia=("Bisection", "method", "halve, five times", r"|x_n-\bar x|\le\frac{b-a}{2^{n+1}}"),
    mo_ta="Solve 5x³ − cos 3x = 0 on [0, 1] by bisection. Record only signs, keep the fractions exact, find x₅ = 27/64, and round the error bound 1/64 the right way.",
    luyen="x³ + x − 1 = 0 on [0, 1]. Find x₅ by bisection and bound its error.",
    dap_an="The midpoints are 1/2 (−), 3/4 (+), 5/8 (−), 11/16 (+), 21/32 (−), 43/64. So x₅ = 43/64 = 0.671875, with error at most 1/64 ≤ 0.0157.",
    the="bisection method, interval halving, error bound, root finding, nonlinear equations")

f = lambda x: 5 * x**3 - np.cos(3 * x)
MA = [(0, 1, "1/2"), (0, .5, "1/4"), (.25, .5, "3/8"), (.375, .5, "7/16"), (.375, .4375, "13/32"), (.40625, .4375, "27/64")]
TEN = [("0", "1"), ("0", "1/2"), ("1/4", "1/2"), ("3/8", "1/2"), ("3/8", "7/16"), ("13/32", "7/16")]
for (a, b, m), (ta, tb) in zip(MA, TEN):
    assert f(a) < 0 < f(b) and eval(m) == (a + b) / 2 and eval(ta) == a and eval(tb) == b


class Bai1_3(Bai):
    def construct(self):
        self.mo("The bisection method", [r"5x^3 - \cos 3x = 0 \quad\text{on } [0,1]", r"\text{Find } x_5 \text{ and bound its error.}"],
                "Bisection is the simplest method there is. Cut the interval in half, keep the half with the root, and repeat.")
        D = DoThi((-0.05, 1.05), (-1.6, 6.3), so=(0, 1))
        self.canh("Here is the curve. ^At 0, f is negative. At 1, it is positive. ^So the root is in between. ^Take the midpoint. f is positive there, ^so the root is in the left half, and the right half can go.",
                  [FadeIn(D.hinh), Create(D.cong(f))], [FadeIn(D.diem(0, f(0), DO)), FadeIn(D.diem(1, f(1), XANH)), r"f(0) = -1 < 0", r"f(1) \approx 5.99 > 0"], None,
                  [FadeIn(D.diem(.5, f(.5), XANH)), FadeIn(D.nhan(r"x_0=\tfrac12", .5, 0, DOWN, XANH, 34)), r"f(\tfrac12) \approx 0.55 > 0"],
                  [FadeIn(Rectangle(width=D.p(1.05, 0)[0] - D.p(.5, 0)[0], height=5.7, stroke_width=0, fill_color=NHAT, fill_opacity=0.18).move_to((D.p(.5, -1.6) + D.p(1.05, 6.3)) / 2)), (r"\text{keep } [0,\tfrac12]", LUC)], td="Halve and keep", nghi=0.8)
        self.canh("The rule: ^the midpoint replaces the end that has the same sign. ^You never need the value of f, only its sign.",
                  None, r"\text{replace the end with the same sign}", None, nghi=0.7)
        self.het_hinh()
        dau = [("+" if f(eval(m)) > 0 else "-") for _, _, m in MA]
        phan = lambda s: s if "/" not in s else r"\tfrac{%s}{%s}" % tuple(s.split("/"))
        rows = [[str(n), (phan(TEN[n][0]), DO), (phan(TEN[n][1]), XANH), (phan(MA[n][2]), LUC if n == 5 else MUC), (dau[n], XANH if dau[n] == "+" else DO)] for n in range(6)]
        t = self.bang_so(["n", "a_n", "b_n", "x_n", r"\text{sign } f(x_n)"], rows, (1, 1.7, 1.7, 1.9, 2.4), x=-4.4, y=2.3, co=52, cao=0.86)
        self.canh("Put it in a table. Set the calculator to radians. ^One half gives plus, so it replaces b. ^One quarter gives minus, so it replaces a. ^Three eighths: minus. It replaces a. ^Seven sixteenths: plus. ^Thirteen over 32: minus. ^And {x₅|x five} is 27 over 64.",
                  *[[FadeIn(t[0]), FadeIn(t[1])] if i == 0 else FadeIn(t[i + 1]) for i in range(6)], td="Only the signs", nghi=0.9)

        self.het_hinh()
        self.bang_rong()
        self.canh("How good is it? ^After n steps, the interval has been halved n times. ^The midpoint is at most half of that away from the root. ^For {x₅|x five}, that is one over 64.",
                  r"b_n - a_n = \frac{b-a}{2^n}", (r"|x_n - \bar x| \le \frac{b-a}{2^{n+1}}", XANH), r"|x_5 - \bar x| \le \frac{1}{2^6} = \frac{1}{64}", td="The error", nghi=0.8)
        self.canh("Now round. ^One over 64 is 0.015625. ^Round it up, to 0.0157. Ordinary rounding would give 0.0156, which is too small. ^And 27 over 64 is 0.421875.",
                  r"~\frac{1}{64} = 0.015625", (r"|x_5 - \bar x| \le 0.0157", LUC), r"x_5 = \frac{27}{64} = 0.421875", td="Rounding: up for the bound")
        self.canh("Can we write 0.4219? ^That moves the answer by 0.000025. ^Compared with 0.0157, it is nothing, so four decimals are plenty. ^Inside the table we kept exact fractions, so rounding never touched the steps.",
                  None, r"|0.4219 - x_5| = 0.000025", (r"x_5 \approx 0.4219", LUC), None, nghi=0.9)
        self.nho([r"x_n = \frac{a_n + b_n}{2}", r"|x_n - \bar x| \le \frac{b-a}{2^{n+1}}", "#Keep fractions exact; round the bound up."],
                 "To recap. ^Take the midpoint, and let it replace the end with the same sign. ^The error is at most this. ^And keep the fractions exact until the end.")
        self.luyen([r"x^3 + x - 1 = 0 \quad\text{on } [0,1]"], "Find x₅ and bound its error.", "Your turn. Find {x₅|x five}, and bound its error.")
