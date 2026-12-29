import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="5.1", ten="Euler's method: follow the slope",
    bia=("Follow", "the slope", "Euler's method", r"y_{k+1}=y_k+h\,f(t_k,y_k)"),
    mo_ta="Solve y′ = y − t² + 1 with the simplest method there is: walk a short step along the slope, then look again. First by hand, then on a calculator. And a surprise: with rounded numbers, ten thousand tiny steps can leave you exactly where you started.",
    luyen="y′ = 1 + y/t, y(1) = 2, h = 0.25. Use Euler's method up to t = 2. The exact solution is y = t ln t + 2t.",
    dap_an="2.75, 3.55, 4.391667, 5.269048. The exact value at 2 is 5.386294, so the error is 0.117.",
    the="euler method, differential equations, initial value problem, step size, round-off error")

from math import exp

f = lambda t, y: y - t * t + 1
ex = lambda t: (t + 1)**2 - .5 * exp(t)


def euler(n, d=None, T=2):
    y, ra = .5, [.5]
    for k in range(n):
        y = y + T / n * f(k * T / n, y)
        y = y if d is None else round(y, d)
        ra.append(y)
    return ra


Y = euler(10)
R = [euler(n, 3)[-1] for n in (10, 100, 1000, 10000)]
assert [f"{r:.3f}" for r in R] == ["4.866", "5.251", "5.047", "0.500"] and f"{Y[10]:.6f}" == "4.865785"


class Bai5_1(Bai):
    def construct(self):
        self.mo("Follow the slope", [r"y' = y - t^2 + 1,\qquad y(0) = 0.5", r"y(2) = \,?"],
                "We know where the solution starts, and the equation tells us its slope at every point. That is like a compass. Can we walk to t equal to 2?")
        self.bang(rong=5.9)
        D = DoThi((-0.05, 2.1), (0, 5.8), so=(0.4, 0.8, 1.2, 1.6, 2), nhan_x="t")
        E = euler(5)
        P = [(.4 * k, E[k]) for k in range(6)]
        self.canh("Start at the first point. ^Compute the slope there, and walk along it for a short step h. ^Now you are at a new point. Look at the slope again, and take another step. ^And so on. ^The true solution is a little above us. Each step leaves it by a small error.",
                  [FadeIn(D.hinh), FadeIn(D.diem(0, .5))], [Create(D.gap_khuc(P[:2])), r"\text{slope} = f(t_k, y_k)"], [Create(D.gap_khuc(P[1:3])), (r"y_{k+1} = y_k + h\,f(t_k, y_k)", XANH)], Create(D.gap_khuc(P[2:])), Create(D.cong(ex, LUC, x=(0, 2))), td="The idea", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("Now with numbers, and h equal to 0.2. ^Put the equation into the formula. ^The first step gives 0.8. ^The second one gives 1.152. ^And the third, 1.5504.",
                  None, (r"y_{k+1} = y_k + 0.2\,(y_k - t_k^2 + 1)", XANH), r"y_1 = 0.5 + 0.2\,(0.5 - 0 + 1) = 0.8", r"y_2 = 0.8 + 0.2\,(0.8 - 0.04 + 1) = 1.152", r"y_3 = 1.152 + 0.2\,(1.152 - 0.16 + 1) = 1.5504", td="Three steps by hand", nghi=0.8)
        self.canh("On the calculator, type one line. ^Press calc, enter Y equal to 0.5 and X equal to 0, and then just keep pressing equals.",
                  "~" + r"Y = Y + 0.2\,(Y - X^2 + 1) \;:\; X = X + 0.2", r"\text{CALC: } Y = 0.5,\ X = 0", td="On a calculator", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["t", r"\text{Euler}", r"\text{exact}", r"\text{error}"], [[f"{.2 * k:.1f}", f"{Y[k]:.4f}", f"{ex(.2 * k):.4f}", f"{ex(.2 * k) - Y[k]:.4f}"] for k in (0, 2, 4, 6, 8, 10)], (1.6, 2.8, 2.8, 2.4), x=-4.8, co=52, cao=0.78)
        self.canh("Here are the results. ^The error grows from step to step. ^At 2, it is 0.44. That is a lot. ^With a step half as big, the error would be about half as big. Euler is simple, but slow.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(r) for r in t[2:6]], FadeIn(t[6]), None, td="How good is it?", nghi=0.9)

        self.het_hinh()
        t = self.bang_so([r"\text{steps}", "h", r"y(2),\ \text{3 decimals}", r"\text{error}"], [["10", "0.2", "4.866", "0.44"], ["100", "0.02", ("5.251", LUC), ("0.05", LUC)], ["1000", "0.002", ("5.047", CAM), ("0.26", CAM)], [r"10\,000", "0.0002", ("0.500", DO), ("4.8", DO)]], (2.2, 2.2, 4.4, 2.2), x=-5.5, co=56, cao=0.92)
        self.canh("So let's take thousands of tiny steps! But suppose we round every step to three decimals. ^With 100 steps, it is better. ^With 1000 steps, it is worse again. ^And with 10 000 steps, we never leave 0.5.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4]), td="Rounding: too many steps", nghi=0.9)
        self.canh("Why? The first step is only 0.0003. ^Rounded to three decimals, 0.5003 is 0.5 again. ^So small steps need many digits. On the calculator, use the memory, and never retype rounded values.",
                  FadeIn(MathTex(r"0.5 + 0.0002\cdot 1.5 = 0.5003 \;\to\; 0.500", font_size=56, color=DO).move_to([0, -2.6, 0])), None, nghi=0.9)
        self.nho([r"y_{k+1} = y_k + h\,f(t_k, y_k)", r"\text{error} \sim h", "#Small steps need more digits."],
                 "To recap. ^New value: old value, plus h times the slope. ^Half the step, half the error. ^But small steps also need more digits.")
        self.luyen([r"y' = 1 + \frac yt,\qquad y(1) = 2,\qquad h = 0.25"], "Find y(2). The exact solution is y = t ln t + 2t.", "Your turn. Use four steps to reach t equal to 2, then compare with the exact solution.")
