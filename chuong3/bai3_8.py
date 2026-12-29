import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.8", ten="Is it a spline? Find the missing coefficient",
    bia=("Is it", "a spline?", "three quick checks", r"g,\ g',\ g'' \text{ continuous}"),
    mo_ta="Two cubics are glued together. Is the result a cubic spline? Three quick checks at the joint answer it. Then find a missing coefficient, and learn to tell a real corner from a harmless rounding gap.",
    luyen="g(x) = 2 − x + x³ on [0, 1] and 2 + 2(x − 1) + 3(x − 1)² − (x − 1)³ on [1, 2]. Is it a natural cubic spline?",
    dap_an="At x = 1 both sides give height 2, slope 2, second derivative 6. At the ends g″(0) = 0 and g″(2) = 6 − 6 = 0. Yes, it is a natural cubic spline.",
    the="cubic spline, continuity check, natural spline, clamped spline, missing coefficient")


class Bai3_8(Bai):
    def construct(self):
        h = r"g(x) = \begin{cases} 1 + 2x - x^3, & 0 \le x \le 1\\ 2 - (x-1) - 3(x-1)^2 + (x-1)^3, & 1 \le x \le 2\end{cases}"
        self.mo("Is this a spline?", [h], "Two cubics, glued together at 1. Is this a natural cubic spline? You can answer that with three quick checks.", co=62)
        self.bang_rong()
        self.canh("Everything happens at the joint. ^The two pieces must agree in height, ^in slope, ^and in the second derivative.",
                  None, r"g_0(1) = g_1(1)", r"g_0'(1) = g_1'(1)", r"g_0''(1) = g_1''(1)", td="Three checks at the joint", nghi=0.6)
        self.het_hinh()
        t = self.bang_so(["", r"\text{left piece}", r"\text{right piece}"], [["g(1)", "1 + 2 - 1 = 2", ("2", LUC)], ["g'(1)", "2 - 3 = -1", ("-1", LUC)], ["g''(1)", "-6", ("2\\cdot(-3) = -6", LUC)]], (2.4, 4.4, 4.0), x=-5.4, co=58, cao=1.0)
        self.canh("For the right piece, there is nothing to compute. Read the coefficients: height 2, slope −1, and twice −3. ^For the left piece: the height is 2. ^The slope is 2 minus 3, so −1. ^And the second derivative is −6. ^All three agree. It is a cubic spline.",
                  [FadeIn(t[0]), *[FadeIn(r[0]) for r in t[1:]], *[FadeIn(r[2]) for r in t[1:]]], FadeIn(t[1][1]), FadeIn(t[2][1]), FadeIn(t[3][1]), None, nghi=0.8)
        self.canh("Is it natural? Check the ends. ^The second derivative is 0 at 0, ^and −6 plus 6, also 0, at 2. ^Yes. It is the natural spline.",
                  None, FadeIn(MathTex(r"g''(0) = 0", font_size=58).move_to([-3, -2.6, 0])), FadeIn(MathTex(r"g''(2) = -6 + 6 = 0", font_size=58).move_to([2.6, -2.6, 0])), None, nghi=0.9)

        self.het_hinh()
        self.bang_rong(co=56, buff=0.42)
        self.canh("Now a missing coefficient. ^Find a, so that this spline passes through 2 and 8. ^First, the joint. The left piece gives 3, then slope 2, then 4. ^The right piece gives the same. So the joint is fine for any a. ^The condition at 2 decides: 3 plus 2 plus 2 plus a is 8. ^So a is 1.",
                  None, r"g = \begin{cases} 2 + x - x^2 + x^3, & 0 \le x \le 1\\ 3 + 2(x-1) + 2(x-1)^2 + a(x-1)^3, & 1 \le x \le 2\end{cases}", r"g_0(1) = 3,\quad g_0'(1) = 1 - 2 + 3 = 2,\quad g_0''(1) = -2 + 6 = 4", None, r"g_1(2) = 3 + 2 + 2 + a = 8", (r"a = 1", LUC), td="Find a", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("Now a real problem. A program prints a spline with two decimals. ^The left piece arrives with slope 1.67 minus 2.01, which is −0.34. ^The right piece leaves with slope −0.33. ^Is this a corner, or just rounding?",
                  r"g_0 = 1.67x - 0.67x^3,\qquad g_1 = 1 - 0.33(x-1) - 2(x-1)^2 + \cdots", r"g_0'(1) = 1.67 - 3\cdot 0.67 = -0.34", r"g_1'(1) = -0.33", None, td="Rounding: gap or corner?", nghi=0.7)
        self.canh("Every printed number may be off by 0.005. ^In the slope, one error counts once, and one counts 3 times. With the other side, that makes 5 times 0.005. ^So rounding alone can explain a gap of 0.025. ^Our gap is 0.01. So this is still a spline. ^A gap of 0.1 would be a real corner.",
                  None, r"(1 + 3 + 1)\cdot 0.005 = 0.025", None, (r"0.01 \le 0.025 \;\Rightarrow\; \text{only rounding}", LUC), (r"0.1 > 0.025 \;\Rightarrow\; \text{a real corner}", DO), nghi=0.8)
        self.nho([r"g,\ g',\ g'' \text{ agree at the joint}", r"\text{natural: } g'' = 0 \text{ at both ends}", "#A gap smaller than the rounding error is not a corner."],
                 "To recap. ^Compare height, slope and second derivative at the joint. ^For a natural spline, also check the ends. ^And before you call something a corner, ask how much rounding can explain.")
        self.luyen([r"g(x) = \begin{cases} 2 - x + x^3, & 0 \le x \le 1\\ 2 + 2(x-1) + 3(x-1)^2 - (x-1)^3, & 1 \le x \le 2\end{cases}"], "Is it a natural cubic spline?", "Your turn. Is this a natural cubic spline?", co=60)
