import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="5.7", ten="Boundary value problems by finite differences",
    bia=("Both ends", "are fixed", "finite differences", r"\frac{y_{k-1}-2y_k+y_{k+1}}{h^2}"),
    mo_ta="When both ends are given, you cannot march from left to right. Replace derivatives by differences, and the problem becomes a small linear system. Includes a check of the real accuracy, and why rounding h is a bad idea.",
    luyen="y″ + 4y = cos x on (0, π/4), y(0) = 0, y(π/4) = 0, h = π/16. Find y₁, y₂, y₃. Do not round h!",
    dap_an="y₁ ≈ −0.072707, y₂ ≈ −0.096389, y₃ ≈ −0.069588. With h rounded to 0.2, y₁ would be −0.076425, about 5% off.",
    the="boundary value problem, finite differences, tridiagonal system, differential equations, rounding the step")

from math import cos, exp, pi

y = np.linalg.solve([[-36, 16, 0], [16, -36, 16], [0, 16, -36]], [-1, -2, -35])
that = lambda x: exp(2) / (exp(4) - 1) * (exp(2 * x) - exp(-2 * x)) + x
assert [f"{v:.6f}" for v in y] == ["0.395125", "0.826531", "1.339569"]
giai = lambda h: np.linalg.solve(np.diag([4 - 2 / h / h] * 3) + np.diag([1 / h / h] * 2, 1) + np.diag([1 / h / h] * 2, -1), [cos(k * pi / 16) for k in (1, 2, 3)])
assert f"{giai(pi / 16)[0]:.6f}" == "-0.072707" and f"{giai(.2)[0]:.6f}" == "-0.076425"


class Bai5_7(Bai):
    def construct(self):
        self.mo("Both ends are fixed", [r"y'' = 4(y - x),\qquad 0 < x < 1", r"y(0) = 0,\qquad y(1) = 2"],
                "Here we know the value at both ends, but not the slope at the start. So we cannot walk from left to right. We must find all the points at once.")
        self.bang(rong=5.9)
        D = DoThi((-0.05, 1.1), (0, 2.2), so=(0.25, 0.5, 0.75, 1))
        hoi = [D.nhan("?", x, 1.0, UP, CAM, 60) for x in (.25, .5, .75)]
        self.canh("Divide the interval into four parts, so h is one quarter. ^The ends are known. ^Three values in the middle are unknown. ^So we need three equations.",
                  FadeIn(D.hinh), [FadeIn(D.diem(0, 0, LUC)), FadeIn(D.diem(1, 2, LUC)), r"y_0 = 0,\quad y_4 = 2"], [*[FadeIn(m) for m in hoi], (r"y_1,\ y_2,\ y_3 = \,?", CAM)], None, td="Three unknowns", nghi=0.7)
        self.canh("At each inner point, replace the second derivative by a difference. ^1 over h squared is 16. ^Put it into the equation, and move every y to the left side.",
                  (r"y''(x_k) \approx \frac{y_{k-1} - 2y_k + y_{k+1}}{h^2}", XANH), r"\frac{1}{h^2} = 16", (r"16y_{k-1} - 36y_k + 16y_{k+1} = -4x_k", XANH), td="Derivative to difference", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("Write it for the three points. ^In the first equation, y 0 is 0. ^In the last one, y 4 is 2, so 32 moves to the right side. ^This gives a small system. The diagonal is strong, so even Gauss–Seidel would work. ^Solve it.",
                  he("-36y_1 & + 16y_2 & & = -1", "16y_1 & - 36y_2 & + 16y_3 & = -2", " & 16y_2 & - 36y_3 & = -3 - 32"), None, None, (r"36 > 16 + 16", LUC), (r"y_1 = 0.395125,\quad y_2 = 0.826531,\quad y_3 = 1.339569", LUC), td="The system", nghi=0.9)
        self.het_hinh()
        self.bang(rong=5.9, co=46)
        self.canh("Here are the three points, and the exact solution. ^They fit very well, with only three unknowns. ^At 0.5, the exact value is 0.824027. We are off by 0.0025. ^So the third decimal is already uncertain. Write 0.83, not 0.826531. ^With h half as big, the error would be 4 times smaller.",
                  [FadeIn(D.hinh), Create(D.cong(that, LUC, x=(0, 1))), *[FadeIn(D.diem((k + 1) / 4, v)) for k, v in enumerate(y)], FadeIn(D.diem(0, 0, LUC)), FadeIn(D.diem(1, 2, LUC))], None, [r"y(0.5) = 0.824027", (r"\text{error} \approx 0.0025", CAM)], (r"y(0.5) \approx 0.83", LUC), r"\text{error} \sim h^2", td="How good is it?", nghi=0.8)

        self.het_hinh()
        t = self.bang_so(["h", r"1/h^2", "y_1"], [[r"\pi/16", "25.94", ("-0.0727", LUC)], ["0.2", "25", ("-0.0764", DO)]], (2.4, 2.8, 3), x=-4.1, y=1.2, co=58, cao=0.95)
        self.bang_rong(y=2.35, co=54)
        self.canh("One more trap. Often h is not a nice number. ^Take this problem, with h equal to pi over 16. That is 0.19635. ^It is tempting to round it to 0.2. ^But 1 over h squared changes from 25.94 to 25, ^and the answer changes by 5 percent. ^So store h in the calculator, and type 1 over M squared.",
                  None, r"y'' + 4y = \cos x,\qquad h = \tfrac{\pi}{16} = 0.19635\ldots", [FadeIn(t[0]), FadeIn(t[1][0]), FadeIn(t[2][0])], [FadeIn(t[1][1]), FadeIn(t[2][1])], [FadeIn(t[1][2]), FadeIn(t[2][2])], FadeIn(chu("Store h in M, then use 1 ÷ M².", 40, LUC).move_to([0, -2.5, 0])), td="Rounding h", nghi=0.8)
        self.nho([r"y'' \approx \dfrac{y_{k-1} - 2y_k + y_{k+1}}{h^2}", "#One equation for each inner point. The ends move to the right side.", r"\text{do not round } h: \text{ it enters as } 1/h^2"],
                 "To recap. ^Replace the second derivative by a difference. ^Write one equation for each inner point. ^And don't round h.")
        self.luyen([r"y'' + 4y = \cos x,\qquad y(0) = 0,\quad y\left(\tfrac{\pi}{4}\right) = 0", r"h = \tfrac{\pi}{16}"], "Find y₁, y₂ and y₃. Do not round h.", "Your turn. Find the three inner values, and don't round h.")
