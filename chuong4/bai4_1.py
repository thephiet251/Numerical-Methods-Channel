import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="4.1", ten="Velocity and acceleration from a table",
    bia=("Velocity", "from a table", "no formula needed", r"v(4) = \,?"),
    mo_ta="A sensor records the position of a car every 2 seconds. Find its velocity at every moment and its acceleration, without any formula for s(t). And see how much half a metre of rounding in the table changes the answer.",
    luyen="Coffee cools: t = 0, 5, 10, 15, 20 min and T = 90, 76.2, 64.8, 55.4, 47.6 °C. Find T′ at every point, and T″(10).",
    dap_an="T′ ≈ −3.00, −2.52, −2.08, −1.72, −1.40 °C/min and T″(10) ≈ 0.08. It cools fastest at the start.",
    the="numerical differentiation, central difference, velocity from data, acceleration, three point formula")

s = [0, 22, 50, 84, 124]
V = [(-3 * s[0] + 4 * s[1] - s[2]) / 4] + [(s[k + 1] - s[k - 1]) / 4 for k in (1, 2, 3)] + [(s[2] - 4 * s[3] + 3 * s[4]) / 4]
assert V == [9.5, 12.5, 15.5, 18.5, 21.5] and (s[1] - 2 * s[2] + s[3]) / 4 == 1.5
C = [90, 76.2, 64.8, 55.4, 47.6]
assert np.allclose([(-3 * C[0] + 4 * C[1] - C[2]) / 10, (C[2] - C[0]) / 10, (C[3] - C[1]) / 10, (C[4] - C[2]) / 10, (C[2] - 4 * C[3] + 3 * C[4]) / 10, (C[1] - 2 * C[2] + C[3]) / 25], [-3, -2.52, -2.08, -1.72, -1.4, .08])


class Bai4_1(Bai):
    def construct(self):
        self.mo("How fast is the car?", [r"\begin{array}{c|ccccc} t \text{ (s)} & 0 & 2 & 4 & 6 & 8\\ \hline s \text{ (m)} & 0 & 22 & 50 & 84 & 124\end{array}", r"v = s'(t),\qquad a = s''(t)"],
                "A sensor records how far a car has gone, every two seconds. How fast is it going? Velocity is a derivative, but there is no formula to differentiate.")
        self.bang(rong=5.8)
        D = DoThi((-0.3, 8.6), (0, 135), so=(2, 4, 6, 8), nhan_x="t")
        f = lambda t: 9.5 * t + .75 * t * t
        pt = lambda: [FadeIn(D.hinh), *[FadeIn(D.diem(2 * k, s[k], MUC)) for k in range(5)]]
        self.canh("The velocity at 4 is the slope of the curve there. ^We cannot draw the tangent, but we can join two points. ^Going forward gives a slope that is too big. Going backward, too small. ^So join the two neighbours instead. This line is almost parallel to the tangent.",
                  [*pt(), Create(D.cong(f))], None, [Create(D.doan((4, 50), (6, 84), DO)), Create(D.doan((2, 22), (4, 50), DO)), (r"\text{forward: } \tfrac{84-50}{2} = 17", DO), (r"\text{backward: } \tfrac{50-22}{2} = 14", DO)],
                  [Create(D.doan((2, 22), (6, 84), LUC, 5)), (r"\text{central: } \tfrac{84-22}{4} = 15.5", LUC)], td="Which slope?", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("This is the central formula. ^Its error shrinks like h squared, not like h. ^At the two ends there is only one neighbour, so we use three points on one side.",
                  (r"f'(x_1) \approx \frac{y_2 - y_0}{2h}", XANH), r"\text{error} \sim h^2", [r"f'(x_0) \approx \frac{-3y_0 + 4y_1 - y_2}{2h}", r"f'(x_2) \approx \frac{y_0 - 4y_1 + 3y_2}{2h}"], td="Three formulas", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["t", "0", "2", "4", "6", "8"], [["s", "0", "22", "50", "84", "124"], ["v", *((f"{v}", LUC) for v in V)]], (1.4, 1.9, 1.9, 1.9, 1.9, 1.9), x=-5.5, co=58, cao=0.95)
        self.bang_rong(y=-0.75, co=54)
        self.canh("Here h is 2, so 2 h is 4. ^At 2: 50 minus 0, over 4, is 12.5. ^At 4 and 6, the same way: 15.5 and 18.5. ^At 0, use the end formula. It gives 9.5. ^And at 8: 21.5 metres per second. That is about 77 kilometres per hour.",
                  [FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2][0])], [FadeIn(t[2][2]), r"v(2) = \tfrac{50 - 0}{4} = 12.5"], [FadeIn(t[2][3]), FadeIn(t[2][4])], [FadeIn(t[2][1]), r"v(0) = \tfrac{-3\cdot 0 + 4\cdot 22 - 50}{4} = 9.5"], [FadeIn(t[2][5]), r"v(8) = \tfrac{50 - 4\cdot 84 + 3\cdot 124}{4} = 21.5"], td="Velocity", nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("Acceleration is the second derivative. ^Left, minus twice the middle, plus right, over h squared. ^At 4, that is 6 over 4: 1.5. ^It fits: the velocity grows by 3 every 2 seconds.",
                  None, (r"f''(x_1) \approx \frac{y_0 - 2y_1 + y_2}{h^2}", XANH), (r"a(4) \approx \frac{22 - 100 + 84}{4} = 1.5\ \text{m/s}^2", LUC), None, td="Acceleration", nghi=0.8)

        self.het_hinh()
        self.bang_rong(buff=0.4, co=56)
        self.canh("The distances were rounded to whole metres. So each one may be off by half a metre. ^For the central formula, two values are off, divided by 4. That is at most 0.25. ^The end formula has bigger weights: 3, 4 and 1. The error can reach 1. ^For the acceleration, the weights add up to 4, and we get 0.5.",
                  r"|\Delta s| \le 0.5", (r"v(4):\quad \frac{0.5 + 0.5}{4} = 0.25", LUC), (r"v(0):\quad \frac{(3 + 4 + 1)\cdot 0.5}{4} = 1", CAM), (r"a(4):\quad \frac{(1 + 2 + 1)\cdot 0.5}{4} = 0.5", DO), td="Rounding: half a metre", nghi=0.8)
        self.canh("So 15.5 is quite safe, but the acceleration could be anything from 1 to 2. ^Derivatives are sensitive to rounding. Higher derivatives even more.",
                  ("~" + r"15.25 \le v(4) \le 15.75,\qquad 1 \le a(4) \le 2", MUC), None, nghi=0.9)
        self.nho([r"\text{inside: } f' \approx \dfrac{y_2-y_0}{2h}", r"\text{ends: } \dfrac{-3y_0+4y_1-y_2}{2h},\quad \dfrac{y_0-4y_1+3y_2}{2h}", r"f'' \approx \dfrac{y_0-2y_1+y_2}{h^2}", "#Derivatives magnify the rounding in the table."],
                 "To recap. ^Inside the table, use the central formula. ^At the ends, use the three-point formulas. ^This gives the second derivative. ^And remember that derivatives magnify rounding errors.")
        self.luyen([r"\begin{array}{c|ccccc} t \text{ (min)} & 0 & 5 & 10 & 15 & 20\\ \hline T\ (^\circ\text{C}) & 90 & 76.2 & 64.8 & 55.4 & 47.6\end{array}"], "Find T′ at every point, and T″(10). When does the coffee cool fastest?", "Your turn. A cup of coffee is cooling. Find the rate of change at every point, and the second derivative at 10.")
