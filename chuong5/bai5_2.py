import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="5.2", ten="Cooling coffee, and why improved Euler is better",
    bia=("Cooling", "coffee", "improved Euler", r"T' = -0.1\,(T-25)"),
    mo_ta="How warm is your coffee after 4 minutes? Euler's method is off by almost one degree. Improved Euler looks at the slope twice and is 30 times better, as long as you don't throw its digits away.",
    luyen="y′ = 1 + y/t, y(1) = 2, h = 0.25. Use improved Euler up to t = 2. Exact value: 5.386294.",
    dap_an="2.775000, 3.600833, 4.468829, 5.372859. The error is 0.013 (Euler: 0.117).",
    the="improved euler, heun method, newton law of cooling, differential equations, rounding")

from decimal import ROUND_HALF_UP, Decimal
from math import exp

g = lambda T: -.1 * (T - 25)
ex = lambda t: 25 + 65 * exp(-.1 * t)


def tron(v, d):
    """Làm tròn như khi tính tay: số 5 ở cuối thì tăng lên."""
    return Decimal(str(round(v, 9))).quantize(Decimal(10) ** -d, ROUND_HALF_UP).__float__()


def chay(kieu, d=None):
    r = (lambda v: v) if d is None else (lambda v: tron(v, d))
    T, ra = 90, [90]
    for _ in range(4):
        a = r(g(T))
        T = r(T + a) if kieu == "E" else r(T + (a + r(g(T + a))) / 2)
        ra.append(T)
    return ra


Eu, He, E1, H1 = chay("E"), chay("H"), chay("E", 1), chay("H", 1)
assert (f"{Eu[4]:.4f}", f"{He[4]:.4f}", f"{E1[4]:.1f}", f"{H1[4]:.1f}", f"{ex(4):.4f}") == ("67.6465", "68.6021", "67.6", "68.7", "68.5708")


class Bai5_2(Bai):
    def construct(self):
        self.mo("Cooling coffee", [r"T' = -0.1\,(T - 25),\qquad T(0) = 90", r"T(4) = \,?"],
                "Your coffee is at 90 degrees, and the room is at 25. The hotter the coffee, the faster it cools. How warm is it after 4 minutes?")
        self.bang_rong(buff=0.45)
        self.canh("First, plain Euler, with a step of one minute. ^Each minute, the coffee loses a tenth of the difference. ^So 83.5 after one minute. ^After four minutes: 67.65. ^The exact answer is 68.57. We are off by almost one degree.",
                  None, (r"T_{k+1} = T_k - 0.1\,(T_k - 25)", XANH), r"T_1 = 90 - 6.5 = 83.5", r"T_4 = 67.6465", (r"T(4) = 25 + 65e^{-0.4} = 68.5708", LUC), td="Plain Euler", nghi=0.8)
        self.het_hinh()
        self.bang(rong=5.8)
        k = lambda t: 1 + 3.2 * exp(-1.1 * t)
        dk = -3.52
        D = DoThi((-0.15, 1.35), (0, 4.8), so=(1,), nhan_x="t")
        p1 = k(0) + dk
        s2 = -1.1 * (p1 - 1)
        self.canh("Why is it too cold? Here is one step, drawn much bigger. ^Euler uses the slope at the start, for the whole step. ^But the coffee cools more slowly as it gets colder. So we go too low. ^Look at the slope at the end of the step, too. ^Then start again, and walk along the average of the two slopes. Much closer.",
                  [FadeIn(D.hinh), Create(D.cong(k, LUC, x=(0, 1.3))), FadeIn(D.diem(0, k(0), MUC))], [Create(D.doan((0, k(0)), (1, p1), DO, 5)), FadeIn(D.diem(1, p1, DO)), (r"K_1 = h\,f(t_k,\ y_k)", DO)], None,
                  [Create(D.doan((.8, p1 - .2 * s2), (1.2, p1 + .2 * s2), CAM, 6)), (r"K_2 = h\,f(t_k + h,\ y_k + K_1)", CAM)], [Create(D.doan((0, k(0)), (1, k(0) + (dk + s2) / 2), XANH, 5)), FadeIn(D.diem(1, k(0) + (dk + s2) / 2, XANH)), (r"y_{k+1} = y_k + \tfrac12(K_1 + K_2)", XANH)], td="Look twice", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("Back to the coffee. ^K 1 is −6.5, as before. ^K 2 is the loss at the predicted temperature, 83.5. That is −5.85. ^Take the average, −6.175. ^So after one minute: 83.825. The exact value is 83.814.",
                  None, r"K_1 = -0.1\,(90 - 25) = -6.5", r"K_2 = -0.1\,(83.5 - 25) = -5.85", r"\tfrac12\,(K_1 + K_2) = -6.175", (r"T_1 = 90 - 6.175 = 83.825", LUC), td="One step", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["t", r"\text{Euler}", r"\text{improved}", r"\text{exact}"], [[str(j), f"{Eu[j]:.4f}", (f"{He[j]:.4f}", XANH), (f"{ex(j):.4f}", LUC)] for j in range(5)], (1.4, 3, 3, 3), x=-5.2, co=54, cao=0.85)
        self.canh("Repeat, and compare. ^After four minutes, improved Euler gives 68.6021. ^The error is 0.03, instead of 0.92. That is 30 times better, for twice the work.",
                  [FadeIn(r) for r in t[:5]], FadeIn(t[5]), None, td="Compare", nghi=0.9)

        self.het_hinh()
        t = self.bang_so(["", r"\text{all digits}", r"\text{rounded to } 0.1", r"\text{exact}"], [[r"\text{Euler}", "67.6465", "67.6", ""], [r"\text{improved}", ("68.6021", LUC), ("68.7", DO), ("68.5708", LUC)]], (2.6, 3, 3.6, 3), x=-6.1, co=56, cao=1.0)
        self.bang_rong(y=-1.0, co=56, buff=0.4)
        self.canh("Now round every step to one decimal, like a thermometer. ^For Euler, it hardly matters. Its own error is almost one degree. ^But improved Euler goes from 68.60 to 68.7. ^Its error grows from 0.03 to 0.13. The rounding is now bigger than the error of the method. ^A better method deserves more digits. Round only the last line.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), (r"0.03 \;\to\; 0.13", DO), ("#A better method deserves more digits.", LUC), td="Rounding every step", nghi=0.8)
        self.nho([r"K_1 = h\,f(t_k,\ y_k)", r"K_2 = h\,f(t_k + h,\ y_k + K_1)", r"y_{k+1} = y_k + \tfrac12(K_1 + K_2),\quad \text{error} \sim h^2", "#Keep all digits. Round only the last line."],
                 "To recap. ^First slope at the start. ^Second slope at the predicted end. ^Walk along the average. ^And keep all the digits until the last line.")
        self.luyen([r"y' = 1 + \frac yt,\qquad y(1) = 2,\qquad h = 0.25"], "Use improved Euler to find y(2). Exact value: 5.386294.", "Your turn. Use improved Euler with four steps, and compare with the exact value.")
