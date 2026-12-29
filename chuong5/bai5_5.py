import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="5.5", ten="Systems of two differential equations",
    bia=("Two unknowns", "at once", "systems, step by step", r"x' = f,\quad y' = g"),
    mo_ta="Two unknown functions that depend on each other. Improved Euler still works: compute both K₁ values, then both K₂ values. Includes the order that people get wrong, the radian trap, and how many digits to report.",
    luyen="x′ = −2x + y, y′ = x − 2y, x(0) = 1, y(0) = 0, h = 0.1. Use improved Euler to find x(0.2) and y(0.2).",
    dap_an="(0.825, 0.08), then x(0.2) ≈ 0.687025 and y(0.2) ≈ 0.132. Exact: 0.683771 and 0.134960.",
    the="system of differential equations, improved euler, heun method, radians, numerical methods")

from math import radians, sin


def buoc(s=sin, d=None):
    r = (lambda v: v) if d is None else (lambda v: round(v, d))
    f = lambda t, x, y: t * x - 2 * y + 1
    g = lambda t, x, y: 2 * x + t * y + s(t)
    a, b = r(.2 * f(1, .25, .75)), r(.2 * g(1, .25, .75))
    c, e = r(.2 * f(1.2, .25 + a, .75 + b)), r(.2 * g(1.2, .25 + a, .75 + b))
    return a, b, c, e, .25 + (a + c) / 2, .75 + (b + e) / 2


K = buoc()
assert [f"{v:.6f}" for v in K] == ["-0.050000", "0.418294", "-0.219318", "0.546798", "0.115341", "1.232546"]
assert f"{buoc(lambda t: sin(radians(t)))[5]:.6f}" == "1.039258"


class Bai5_5(Bai):
    def construct(self):
        self.mo("Two unknowns at once", [r"x' = tx - 2y + 1,\qquad y' = 2x + ty + \sin t", r"x(1) = 0.25,\quad y(1) = 0.75,\quad h = 0.2"],
                "Two unknown functions, x and y, and each one depends on the other. Think of rabbits and foxes. Let's take one step with improved Euler.")
        self.bang_rong(buff=0.45)
        self.canh("The method does not change. ^Only now, every K has two parts: one for x, and one for y. ^First, both parts of K 1. ^Then both parts of K 2, at the predicted point. ^Never finish x first and then do y. They need each other.",
                  None, None, (r"K_{1x} = h\,f(t,\,x,\,y),\qquad K_{1y} = h\,g(t,\,x,\,y)", XANH), (r"K_{2x},\ K_{2y}:\ \text{at } (t + h,\ x + K_{1x},\ y + K_{1y})", CAM), ("#Both parts of K₁ first. Then both parts of K₂.", DO), td="The order matters", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.45, co=56)
        self.canh("K 1 at the start: t is 1, x is 0.25, y is 0.75. ^The x part is −0.05. ^The y part uses the sine of 1. It is 0.418294. ^So the predicted point is 0.2 and 1.168294.",
                  r"t = 1,\quad x = 0.25,\quad y = 0.75", (r"K_{1x} = 0.2\,(1\cdot 0.25 - 2\cdot 0.75 + 1) = -0.05", XANH), (r"K_{1y} = 0.2\,(2\cdot 0.25 + 1\cdot 0.75 + \sin 1) = 0.418294", XANH), r"\text{predicted: } (0.2,\ 1.168294)", td="K₁", nghi=0.8)
        self.canh("Now K 2, with t equal to 1.2, at the predicted point. ^The x part is −0.219318. ^The y part is 0.546798.",
                  "~" + r"t = 1.2,\quad x = 0.2,\quad y = 1.168294", (r"K_{2x} = 0.2\,(1.2\cdot 0.2 - 2\cdot 1.168294 + 1) = -0.219318", CAM), (r"K_{2y} = 0.2\,(2\cdot 0.2 + 1.2\cdot 1.168294 + \sin 1.2) = 0.546798", CAM), td="K₂", nghi=0.8)
        self.canh("Finish with the averages. ^x at 1.2 is about 0.115341. ^y at 1.2 is about 1.232546.",
                  None, (r"x_1 = 0.25 + \tfrac12(-0.05 - 0.219318) = 0.115341", LUC), (r"y_1 = 0.75 + \tfrac12(0.418294 + 0.546798) = 1.232546", LUC), nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("Check your calculator. The sine of 1 means 1 radian. ^In radians it is 0.84. In degrees, 0.017. ^In degree mode, you get y equal to 1.039 instead of 1.233. ^No rounding error in this course is as big as a wrong angle mode.",
                  None, r"\sin(1\ \text{rad}) = 0.8415,\qquad \sin(1^\circ) = 0.0175", (r"\text{degree mode: } y_1 = 1.039", DO), ("#Always set the calculator to radians.", LUC), td="The radian trap", nghi=0.8)

        self.het_hinh()
        t = self.bang_so(["", "x(1.2)", "y(1.2)"], [[r"\text{K with 2 decimals}", f"{buoc(d=2)[4]:.4f}", f"{buoc(d=2)[5]:.4f}"], [r"\text{K with 6 decimals}", "0.115341", "1.232546"], [r"\text{true value}", ("0.101084", LUC), ("1.221898", LUC)]], (4.6, 3, 3), x=-5.3, co=56, cao=0.95)
        self.canh("How many digits should we report? ^Rounding the K's to two decimals changes the third decimal. ^But compare with the true values, computed with tiny steps. ^Our answers are off by 0.014 and 0.011. ^So the six decimals look nice, but only the first one is safe. ^Say x is about 0.1, and y is about 1.2. For more digits, take a smaller step.",
                  FadeIn(t[0]), [FadeIn(t[1]), FadeIn(t[2])], FadeIn(t[3]), None, None, FadeIn(MathTex(r"x(1.2) \approx 0.1,\qquad y(1.2) \approx 1.2", font_size=60, color=LUC).move_to([0, -2.5, 0])), td="Rounding: what is safe?", nghi=0.8)
        self.nho([r"K_{1x},\,K_{1y} \;\to\; K_{2x},\,K_{2y}", "#Calculator in radians.", "#Many decimals do not mean many correct digits."],
                 "To recap. ^Compute both parts of K 1, then both parts of K 2. ^Keep the calculator in radians. ^And remember: many decimals do not mean many correct digits.")
        self.luyen([r"x' = -2x + y,\qquad y' = x - 2y", r"x(0) = 1,\quad y(0) = 0,\quad h = 0.1"], "Use improved Euler to find x(0.2) and y(0.2).", "Your turn. Take two steps of improved Euler.")
