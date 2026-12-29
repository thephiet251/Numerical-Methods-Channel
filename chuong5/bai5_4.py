import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="5.4", ten="When the step is too big, the solution blows up",
    bia=("The step", "is too big!", "stability of Euler's method", r"h < \tfrac{2}{|\lambda|}"),
    mo_ta="The true solution of y′ = −10y dies out quietly. Euler's method with h = 0.25 explodes. Find the exact limit for the step, and watch one rounding error of a millionth grow to 11.",
    luyen="y′ = −5y, y(0) = 1, solved with Euler's method. For which h does y_k go to 0? For which h does it never change sign?",
    dap_an="y_k = (1 − 5h)^k. It goes to 0 when |1 − 5h| < 1, so 0 < h < 0.4. It keeps its sign when 1 − 5h > 0, so h < 0.2.",
    the="stability, euler method, step size, stiff equations, error growth, differential equations")

from math import exp

assert abs(1e-6 * 1.5**40 - 11.06) < .01 and abs(1e-6 * 1.5**20 - .0033) < 1e-4 and abs(1e-6 * 1.5**30 - .19) < .01


class Bai5_4(Bai):
    def construct(self):
        self.mo("The step is too big", [r"y' = -10y,\qquad y(0) = 1", r"y = e^{-10t} \to 0"],
                "This solution falls quickly to zero. Nothing could be simpler. So why does Euler's method explode?")
        self.bang(rong=5.5)
        D = DoThi((-0.05, 2.1), (-8.5, 6), so=(0.5, 1, 1.5, 2), nhan_x="t")
        P = [(.25 * k, (-1.5)**k) for k in range(6)]
        self.canh("Put the equation into Euler's formula. ^Each step multiplies y by the same number: 1 minus 10 h. ^With h equal to 0.25, that number is −1.5. ^So y jumps to −1.5, then 2.25, then −3.4. ^The true solution is this quiet green line.",
                  r"y_{k+1} = y_k - 10h\,y_k", (r"y_{k+1} = (1 - 10h)\,y_k", XANH), (r"h = 0.25:\quad 1 - 10h = -1.5", DO), [FadeIn(D.hinh), Create(D.gap_khuc(P))], Create(D.cong(lambda t: exp(-10 * t), LUC, x=(0, 2))), td="One multiplier", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["h", "1 - 10h", "y_1", "y_2", "y_3", "y_4"], [["0.25", ("-1.5", DO), "-1.5", "2.25", "-3.38", "5.06"], ["0.2", ("-1", CAM), "-1", "1", "-1", "1"], ["0.15", "-0.5", "-0.5", "0.25", "-0.125", "0.063"], ["0.05", ("0.5", LUC), "0.5", "0.25", "0.125", "0.063"]], (1.6, 2.2, 1.9, 1.9, 1.9, 1.9), x=-5.7, co=54, cao=0.92)
        self.canh("Try other steps. ^With 0.25, it explodes. ^With 0.2, it jumps between 1 and −1 forever. ^With 0.15, it goes to 0, but it still changes sign. ^With 0.05, it behaves like the real solution.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4]), td="Four steps", nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("So the multiplier must be smaller than 1 in size. ^Solve that for h: it must be less than 0.2. ^In general, for y prime equals lambda y with a negative lambda, h must be less than 2 over the size of lambda. ^And to avoid the jumping, take less than half of that.",
                  (r"|1 - 10h| < 1", XANH), r"-1 < 1 - 10h \;\Rightarrow\; h < 0.2", (r"y' = \lambda y,\ \lambda < 0:\qquad h < \frac{2}{|\lambda|}", LUC), r"\text{no jumping: } h < \frac{1}{|\lambda|}", td="The limit", nghi=0.8)
        self.canh("This is called stability. It is not about accuracy. ^A bit too big, and the answer is not slightly wrong. It is nonsense.",
                  None, None, nghi=0.7)

        self.het_hinh()
        t = self.bang_so([r"\text{step}", r"\text{error with } h = 0.25", r"\text{error with } h = 0.05"], [["0", "0.000001", "0.000001"], ["10", "0.00006", (r"10^{-9}", LUC)], ["20", "0.0033", (r"10^{-12}", LUC)], ["30", ("0.19", CAM), (r"10^{-15}", LUC)], ["40", ("11", DO), (r"10^{-18}", LUC)]], (1.8, 4.4, 4.4), x=-5.3, co=54, cao=0.8)
        self.canh("And what about rounding? Suppose one value is off by one millionth. That error is multiplied by the same number, at every step. ^With 1.5, after 20 steps it is 0.003. ^After 30, 0.19. ^After 40 steps, it is 11. ^With a good step, the same error is cut in half each time, and disappears.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(t[2][:2]), FadeIn(t[3][:2])], FadeIn(t[4][:2]), FadeIn(t[5][:2]), [FadeIn(r[2]) for r in t[2:]], td="Rounding errors: they grow or die", nghi=0.9)
        self.canh("So more digits do not cure an unstable method. ^They only delay the explosion. The cure is a smaller step.",
                  None, FadeIn(chu("More digits only delay the explosion. Take a smaller step.", 32, LUC).move_to([0, -2.95, 0])), nghi=0.9)
        self.nho([r"y' = \lambda y:\quad y_{k+1} = (1 + h\lambda)\,y_k", r"\text{stable when } |1 + h\lambda| < 1,\quad h < \dfrac{2}{|\lambda|}", "#Stable: rounding errors die. Unstable: they grow."],
                 "To recap. ^Each step multiplies by 1 plus h lambda. ^Keep that below 1 in size. ^Then rounding errors die out, instead of growing.")
        self.luyen([r"y' = -5y,\qquad y(0) = 1"], "For which h does Euler go to 0? For which h does it never change sign?", "Your turn. For which steps h does Euler's method go to zero? And for which h does it never change sign?")
