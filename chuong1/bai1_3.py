import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.3", ten="Bisection: find the root, and how many steps you need",
    bia=("Bisection", "method", "how many steps?", r"n>\log_2\frac{b-a}{\varepsilon}-1"),
    mo_ta="Solve 5x³ − cos 3x = 0 on [0, 1] by bisection: record only signs, keep the fractions exact, and bound the error. Then turn the error formula around: how many steps guarantee an error below ε? Find n for ε = 10⁻⁶, solve x = tan x with error below 0.01, and see how careless rounding of the final answer can break the promise.",
    luyen="ln x + x − 2 = 0 on [1, 2], error below 0.01. How many steps, and what is the answer?",
    dap_an="1/2ⁿ⁺¹ < 0.01 gives 2ⁿ⁺¹ > 100, so n = 6. The midpoints lead to x₆ = 1.5546875 (exact root 1.557146).",
    the="bisection method, interval halving, number of iterations, tolerance, error bound, root finding, x = tan x")

f = lambda x: 5 * x**3 - np.cos(3 * x)
MA = [(0, 1, "1/2"), (0, .5, "1/4"), (.25, .5, "3/8"), (.375, .5, "7/16"), (.375, .4375, "13/32"), (.40625, .4375, "27/64")]
TEN = [("0", "1"), ("0", "1/2"), ("1/4", "1/2"), ("3/8", "1/2"), ("3/8", "7/16"), ("13/32", "7/16")]
for (a, b, m), (ta, tb) in zip(MA, TEN):
    assert f(a) < 0 < f(b) and eval(m) == (a + b) / 2 and eval(ta) == a and eval(tb) == b
g = lambda x: x - np.tan(x)
assert 2**19 < 10**6 < 2**20 and f"{np.log2(1e6) - 1:.4f}"[:5] == "18.93" and 2**4 < 25 < 2**5


class Bai1_3(Bai):
    def construct(self):
        self.mo("The bisection method", [r"5x^3 - \cos 3x = 0 \quad\text{on } [0,1]", r"\text{Find } x_5.\quad \text{How many steps for error} < \varepsilon\,?"],
                "Bisection is the simplest method there is. Cut the interval in half, keep the half with the root, and repeat. And you can tell how many steps you need, before you start.")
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

        # Số bước để sai số nhỏ hơn epsilon
        self.het_hinh()
        self.bang_rong(co=58, buff=0.34)
        self.canh("Now turn the question around. ^You want an error below epsilon. How many steps do you need? ^Start from the error formula, ^and solve it for n. Two to the n plus one must be more than the length over epsilon. ^So n is more than log base two of that, minus one.",
                  None, r"\text{want: } |x_n - \bar x| < \varepsilon", r"\frac{b-a}{2^{n+1}} < \varepsilon", (r"2^{n+1} > \frac{b-a}{\varepsilon}", XANH), (r"n > \log_2 \frac{b-a}{\varepsilon} - 1", LUC), td="How many steps?", nghi=1)
        self.canh("Try it on our equation, with epsilon equal to one millionth. ^Two to the n plus one must be more than a million. ^The formula gives 18.93. ^A number of steps is always rounded up, so n is 19. ^Eighteen steps would leave an error of up to 1.91 millionths, almost twice what we allow.",
                  r"~[0,1],\quad \varepsilon = 10^{-6}", (r"2^{n+1} > 10^6", XANH), r"n > \log_2 10^6 - 1 = 18.93\ldots", (r"n = 19 \quad(\text{round up})", LUC), (r"n = 18:\quad \frac{1}{2^{19}} \approx 1.91\times 10^{-6}", DO), td="Rounding: steps go up", nghi=1)

        self.het_hinh()
        self.bang_rong()
        self.canh("Now a complete problem. ^Solve x equals tan x, on the interval from 4 to 4.5, with an error below 0.01. ^The length is one half, so two to the n must be more than 25. ^That gives n equals 5.",
                  [r"x = \tan x \text{ on } [4,\,4.5],\quad \varepsilon = 0.01"], r"\frac{0.5}{2^{n+1}} < 0.01 \iff 2^n > 25", (r"n = 5", LUC), td="x = tan x", nghi=0.7)
        a, b, rows = 4.0, 4.5, []
        for n in range(6):
            x = (a + b) / 2
            assert g(a) > 0 > g(b) and g(x) > 0
            rows.append([str(n), (f"{a:.10g}", XANH), (f"{b:.10g}", DO), (f"{x:.10g}", LUC if n == 5 else MUC), ("+", XANH)])
            a = x
        self.xoa_bang = self.xoa()
        t = self.bang_so(["n", "a_n", "b_n", "x_n", r"\text{sign } f(x_n)"], rows, (0.9, 2.3, 1.5, 2.8, 2.4), x=-5.0, y=2.3, co=48, cao=0.8)
        self.canh("Move everything to one side. ^At 4 it is positive, and at 4.5 it is negative. ^The first midpoint is 4.25. Positive, so it replaces a. ^And this happens again, ^and again. The right end never moves. ^After step 5, we have 4.4921875.",
                  [*self.xoa_bang, FadeIn(t[0])], [FadeIn(t[1])], [FadeIn(t[2])], [FadeIn(t[3]), FadeIn(t[4])], [FadeIn(t[5]), FadeIn(t[6])], td="f(x) = x − tan x, in radians", nghi=0.9)

        self.het_hinh()
        self.bang_rong()
        self.canh("Careful with the last rounding. ^The bound for {x₅|x five} is one over 128, which is 0.0078125. ^If you write 4.49, you add an extra error of 0.0021875. ^Together, that is exactly 0.01. Not below it. The promise is broken. ^Write 4.4922 instead, and the extra error is tiny.",
                  r"|x_5 - \bar x| \le \frac{0.5}{2^6} = 0.0078125", (r"4.49:\quad 0.0078125 + 0.0021875 = 0.01", DO), None, (r"\bar x \approx 4.4922:\quad 0.0078125 + 0.0000125 < 0.01", LUC), td="Rounding: the last step counts", nghi=1)
        self.nho([r"|x_n - \bar x| \le \frac{b-a}{2^{n+1}}", r"n > \log_2\frac{b-a}{\varepsilon} - 1 \text{ : round it up}", r"\text{total error} = \text{method} + \text{rounding}"],
                 "To recap. ^After n steps, the error is at most this. ^For an error below epsilon, find n from this formula, and round it up. ^And remember that rounding the answer adds its own error.")
        self.luyen([r"\ln x + x - 2 = 0 \quad\text{on } [1,2]", r"\text{error} < 0.01"], "How many steps? What is the answer?", "Your turn. How many steps do you need, and what is the answer?")
