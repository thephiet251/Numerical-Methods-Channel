import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="5.3", ten="Runge–Kutta 4: one full step, done carefully",
    bia=("Runge–Kutta", "step by step", "four slopes, six digits", r"\tfrac16(K_1+2K_2+2K_3+K_4)"),
    mo_ta="Two steps of RK4 for y′ = −2ty, and six correct digits. Compute the four slopes in the right order, put them together, and see how rounding the K's throws the accuracy away.",
    luyen="y′ = y/t − (y/t)², y(1) = 1, h = 0.1. Use RK4 to find y(1.2). Exact solution: y = t/(1 + ln t).",
    dap_an="y(1.1) ≈ 1.004282, y(1.2) ≈ 1.014952. The exact value is also 1.014952.",
    the="runge kutta 4, rk4 by hand, differential equations, initial value problem, rounding error")

from math import exp


def rk(d=None):
    r = (lambda v: v) if d is None else (lambda v: round(v, d))
    f = lambda t, y: -2 * t * y
    y, ra = 1, []
    for t in (0, .2):
        a = r(.2 * f(t, y))
        b = r(.2 * f(t + .1, y + a / 2))
        c = r(.2 * f(t + .1, y + b / 2))
        d_ = r(.2 * f(t + .2, y + c))
        y = r(y + (a + 2 * b + 2 * c + d_) / 6)
        ra.append((a, b, c, d_, y))
    return ra


A = rk()
assert [f"{v:.6f}" for v in A[1]] == ["-0.076863", "-0.110683", "-0.108654", "-0.136342", "0.852143"] and f"{exp(-.16):.6f}" == "0.852144"
assert [rk(d)[1][4] for d in (2, 3, 4)] == [.85, .852, .8521]


class Bai5_3(Bai):
    def construct(self):
        self.mo("Four slopes, six digits", [r"y' = -2ty,\qquad y(0) = 1", r"h = 0.2,\qquad y(0.4) = \,?"],
                "This is the most popular method for differential equations. With only two steps, it gives six correct digits. But you must do each step carefully.")
        self.bang(rong=5.9)
        D = DoThi((-0.1, 1.15), (0, 1), so=(0, 0.5, 1), nhan_x="t")
        c = lambda t: .15 + .75 * t**1.6
        do = lambda x, s, m: Create(D.doan((x - .1, c(x) - .1 * s), (x + .1, c(x) + .1 * s), m, 8))
        self.canh("The idea: look at the slope four times in one step. ^Once at the start. ^Twice in the middle. ^And once at the end. ^Then take an average, where the middle counts more.",
                  [FadeIn(D.hinh), Create(D.cong(c, NHAT, x=(0, 1.1)))], [do(.02, .1, XANH), (r"K_1 = h\,f(t,\ y)", XANH)], [do(.5, .75, CAM), (r"K_2 = h\,f\left(t + \tfrac h2,\ y + \tfrac{K_1}2\right)", CAM), (r"K_3 = h\,f\left(t + \tfrac h2,\ y + \tfrac{K_2}2\right)", CAM)], [do(1, 1.2, DO), (r"K_4 = h\,f(t + h,\ y + K_3)", DO)], (r"y_{\text{new}} = y + \tfrac16(K_1 + 2K_2 + 2K_3 + K_4)", LUC), td="Four slopes", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.42, co=56)
        self.canh("Now the first step, from t equal to 0. ^K 1: t is 0, so it is 0. ^K 2: the middle, t is 0.1, and y is still 1. ^K 3: again t is 0.1, but now y is 1 minus 0.02. ^K 4: the end, t is 0.2, and y is 1 minus 0.0392. ^Notice that every K uses the one just before it.",
                  None, (r"K_1 = 0.2\,(-2\cdot 0\cdot 1) = 0", XANH), (r"K_2 = 0.2\,(-2\cdot 0.1\cdot 1) = -0.04", CAM), (r"K_3 = 0.2\,(-2\cdot 0.1\cdot 0.98) = -0.0392", CAM), (r"K_4 = 0.2\,(-2\cdot 0.2\cdot 0.9608) = -0.076864", DO), None, td="First step", nghi=0.8)
        self.canh("Put them together: once, twice, twice, once, over 6. ^y at 0.2 is 0.960789. The exact value has the same six digits.",
                  r"y_1 = 1 + \tfrac16\,(0 - 0.08 - 0.0784 - 0.076864)", (r"y(0.2) \approx 0.960789", LUC), nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["", "t", "y", "K"], [["K_1", "0.2", f"{A[0][4]:.6f}", f"{A[1][0]:.6f}"], ["K_2", "0.3", f"{A[0][4] + A[1][0] / 2:.6f}", f"{A[1][1]:.6f}"], ["K_3", "0.3", f"{A[0][4] + A[1][1] / 2:.6f}", f"{A[1][2]:.6f}"], ["K_4", "0.4", f"{A[0][4] + A[1][2]:.6f}", f"{A[1][3]:.6f}"]], (1.6, 1.8, 3, 3), x=-4.7, co=54, cao=0.85)
        self.canh("The second step is the same, starting from 0.2. ^A small table keeps it tidy: which t, which y, and then K. ^The result is 0.852143. ^The exact value is 0.852144.",
                  FadeIn(t[0]), [FadeIn(r) for r in t[1:]], FadeIn(MathTex(r"y(0.4) \approx 0.852143", font_size=60, color=LUC).move_to([0, -2.55, 0])), None, td="Second step", nghi=0.9)

        self.het_hinh()
        t = self.bang_so([r"\text{decimals}", r"y(0.4)", r"\text{error}"], [["2", ("0.85", DO), r"2\cdot 10^{-3}"], ["3", ("0.852", CAM), r"1\cdot 10^{-4}"], ["4", "0.8521", r"4\cdot 10^{-5}"], [r"\text{all}", ("0.852143", LUC), (r"8\cdot 10^{-7}", LUC)]], (2.8, 3, 3), x=-4.4, co=56, cao=0.9)
        self.canh("What if you round every K along the way? ^With two decimals, only two digits are left. ^With three or four, a bit more. ^With all the digits, the error is less than one millionth. ^RK4 works hard for its accuracy. Rounding the K's throws it away. ^So store each K in the calculator: A, B, C and D.",
                  FadeIn(t[0]), FadeIn(t[1]), [FadeIn(t[2]), FadeIn(t[3])], FadeIn(t[4]), None, FadeIn(chu("Store the K's in A, B, C, D. Do not retype them.", 38, LUC).move_to([0, -2.9, 0])), td="Rounding the K's", nghi=0.8)
        self.nho([r"K_1 \to K_2 \to K_3 \to K_4,\ \text{each from the one before}", r"y_{k+1} = y_k + \tfrac16(K_1 + 2K_2 + 2K_3 + K_4)", r"\text{error} \sim h^4", "#Keep every digit of every K."],
                 "To recap. ^Compute the four K's in order. ^Average them with weights 1, 2, 2, 1. ^Half the step makes the error 16 times smaller. ^And keep every digit of every K.")
        self.luyen([r"y' = \frac yt - \left(\frac yt\right)^2,\quad y(1) = 1,\quad h = 0.1"], "Find y(1.2). Exact solution: y = t/(1 + ln t).", "Your turn. Use two steps of RK4 to find y at 1.2.")
