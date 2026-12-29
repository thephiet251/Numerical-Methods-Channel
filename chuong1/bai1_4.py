import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.4", ten="Bisection: how many steps do you need?",
    bia=("Bisection:", "how many steps?", "decide before you start", r"2^{n+1}>\frac{b-a}{\varepsilon}"),
    mo_ta="With bisection you know the number of steps before you start. Find it for x³ + x − 1 = 0 with error below 10⁻⁶, then solve x = tan x on [4, 4.5] with error below 0.01, and see how careless rounding of the final answer can break the promise.",
    luyen="ln x + x − 2 = 0 on [1, 2], error below 0.01. How many steps, and what is the answer?",
    dap_an="1/2ⁿ⁺¹ < 0.01 gives 2ⁿ⁺¹ > 100, so n = 6. The midpoints lead to x₆ = 1.5546875 (exact root 1.557146).",
    the="bisection method, number of iterations, tolerance, x = tan x, rounding, root finding")

f = lambda x: x - np.tan(x)


class Bai1_4(Bai):
    def construct(self):
        self.mo("How many steps?", [r"x^3 + x - 1 = 0 \quad\text{on } [0,1]", r"\text{error} < 10^{-6}"],
                "Bisection has one great advantage. You can tell how many steps you need, before you start.")
        self.bang_rong()
        self.canh("The error after step n is at most ^the length, over two to the n plus one. ^We want it below one millionth. ^So two to the n plus one must be more than a million.",
                  r"|x_n - \bar x| \le \frac{b-a}{2^{n+1}}", r"\frac{1-0}{2^{n+1}} < 10^{-6}", (r"2^{n+1} > 10^6", XANH), td="Count first")
        self.canh("^Two to the 19 is about half a million. Not enough. ^Two to the 20 is just over a million. ^So n plus one is 20, and n is 19.",
                  (r"~2^{19} = 524\,288", DO), (r"2^{20} = 1\,048\,576", LUC), (r"n + 1 = 20 \;\Rightarrow\; n = 19", LUC), nghi=0.8)
        self.canh("^With logarithms, you get 18.93. ^Always round the number of steps up. ^Eighteen steps would leave an error of up to 1.91 millionths, almost twice what we allow.",
                  r"~n > \log_2 10^6 - 1 = 18.93\ldots", (r"n = 19 \quad(\text{round up})", LUC), (r"n = 18:\quad \frac{1}{2^{19}} \approx 1.91\times 10^{-6}", DO), td="Rounding: steps go up", nghi=0.9)

        self.het_hinh()
        self.bang_rong()
        self.canh("Now a complete problem. ^Solve x equals tan x, on the interval from 4 to 4.5, with an error below 0.01. ^The length is one half, so we need two to the n to be more than 25. ^That gives n equals 5.",
                  [r"x = \tan x \text{ on } [4,\,4.5],\quad \text{error} < 0.01"], r"\frac{0.5}{2^{n+1}} < 0.01 \iff 2^n > 25", (r"n = 5", LUC), td="x = tan x", nghi=0.7)
        a, b, rows = 4.0, 4.5, []
        for n in range(6):
            x = (a + b) / 2
            assert f(a) > 0 > f(b) and f(x) > 0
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
        self.nho([r"2^{n+1} > \frac{b-a}{\varepsilon}", "#Round the number of steps up.", r"\text{total error} = \text{method} + \text{rounding}"],
                 "To recap. ^Find n from this inequality. ^Round it up. ^And remember that rounding the answer adds its own error to the error of the method.")
        self.luyen([r"\ln x + x - 2 = 0 \quad\text{on } [1,2]", r"\text{error} < 0.01"], "How many steps? What is the answer?", "Your turn. How many steps do you need, and what is the answer?")
