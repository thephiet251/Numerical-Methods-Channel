import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="4.6", ten="Gaussian quadrature: two points, surprisingly good",
    bia=("Only", "two points?", "Gaussian quadrature", r"t = \pm\tfrac{1}{\sqrt3}"),
    mo_ta="Two function values, and an answer better than Simpson with three. Compute ∫₀¹ e^(−x²) dx with Gauss's two-point rule, understand where 1/√3 comes from, and see why you must not round it to 0.58.",
    luyen="Compute ∫₁² dx/x with the two-point Gauss rule. Compare with ln 2 = 0.693147.",
    dap_an="x = 1.5 ∓ 0.288675 = 1.211325 and 1.788675. G₂ = (0.825542 + 0.559073)/2 ≈ 0.692308, error 8.4·10⁻⁴.",
    the="gaussian quadrature, gauss legendre, two point rule, numerical integration, simpson comparison")

from math import exp

f = lambda x: exp(-x * x)
G = lambda t: .5 * (f((1 - t) / 2) + f((1 + t) / 2))
I = .7468241
g = 3**-.5
assert (f"{G(g):.6f}", f"{G(.58):.6f}", f"{G(.5774):.6f}", f"{(1 + 4 * f(.5) + f(1)) / 6:.6f}") == ("0.746595", "0.746301", "0.746589", "0.747180")


class Bai4_6(Bai):
    def construct(self):
        self.mo("Only two points", [r"I = \int_0^1 e^{-x^2}dx \approx 0.746824"],
                "This integral has no simple antiderivative, but it appears everywhere in statistics. With only two function values, how close can we get? Closer than you think, if you choose the points well.")
        self.bang(rong=5.7)
        h = lambda t: 1 + t * t + .4 * t**3
        D = DoThi((-1.15, 1.15), (0, 2.6), so=(-1, 1), nhan_x="t")
        L = lambda t: h(-g) + (h(g) - h(-g)) / (2 * g) * (t + g)
        self.canh("The trapezoid rule uses the two ends. ^Here that is far too much area. ^Gauss had a better idea: move the two points inside. ^Then the line is too high in the middle, and too low at the ends. ^In the right position, the two errors cancel.",
                  [FadeIn(D.hinh), FadeIn(D.to(h, -1, 1)), Create(D.cong(h, x=(-1, 1)))], Create(D.doan((-1, h(-1)), (1, h(1)), DO)), [Create(D.doan((-1, L(-1)), (1, L(1)), LUC, 5)), FadeIn(D.diem(-g, h(-g), LUC)), FadeIn(D.diem(g, h(g), LUC))], None, None, td="Move the points", nghi=0.7)
        self.canh("Which position? ^Ask that the rule is exact for t squared. ^Then t is 1 over root 3. ^And by symmetry, it is exact for every cubic, too.",
                  None, r"2t^2 = \int_{-1}^{1} t^2dt = \tfrac23", (r"t = \pm\frac{1}{\sqrt3} \approx \pm 0.577350", LUC), None, td="Where are they?", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.42, co=58)
        self.canh("Our interval is not −1 to 1, so we shift and stretch. ^Start in the middle, and go half the length times t to each side. ^Here the middle is 0.5, and the half length is 0.5. ^So the points are 0.211325 and 0.788675.",
                  None, (r"x = \frac{a+b}{2} \pm \frac{b-a}{2}\cdot\frac{1}{\sqrt3}", XANH), r"x = 0.5 \pm 0.5\cdot 0.577350", (r"x_1 = 0.211325,\qquad x_2 = 0.788675", LUC), td="Our interval", nghi=0.8)
        self.canh("Compute the function at both points. ^Add them, and multiply by the half length. ^The result is 0.746595. ^The error is only 0.00023.",
                  "~" + r"e^{-x_1^2} = 0.956324,\qquad e^{-x_2^2} = 0.536865", r"G_2 = 0.5\,(0.956324 + 0.536865)", (r"G_2 = 0.746595", LUC), r"|I - G_2| \approx 2.3\cdot 10^{-4}", td="Two values", nghi=0.9)
        self.het_hinh()
        t = self.bang_so([r"\text{rule}", r"\text{values}", r"\text{result}", r"\text{error}"], [[r"\text{trapezoid}", "2", f"{(1 + f(1)) / 2:.6f}", (r"6.3\cdot 10^{-2}", DO)], [r"\text{Simpson}", "3", "0.747180", r"3.6\cdot 10^{-4}"], [r"\text{Gauss}", "2", "0.746595", (r"2.3\cdot 10^{-4}", LUC)], [r"\text{Gauss}", "3", "0.746815", (r"9.5\cdot 10^{-6}", LUC)]], (3, 1.8, 3, 3), x=-5.4, co=56, cao=0.95)
        self.canh("Let's compare. ^The trapezoid with two values is off by 0.06. ^Simpson needs three values. ^Gauss with two values is better than Simpson with three. ^And Gauss with three points is almost perfect.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4]), td="Compare", nghi=0.9)

        self.het_hinh()
        t = self.bang_so([r"1/\sqrt3 \approx", "G_2", r"\text{shift}"], [["0.577350", "0.746595", ""], ["0.5774", "0.746589", (r"6\cdot 10^{-6}", LUC)], ["0.58", "0.746301", (r"3\cdot 10^{-4}", DO)]], (3, 3.2, 3), x=-4.6, co=58, cao=0.95)
        self.canh("The whole trick is in the position of the points. So what if you round it? ^With 0.5774, nothing really changes. ^With 0.58, the rounding costs more than the error of the method itself. ^So never round the node. Type 1 over root 3, and let the calculator keep it.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2]), FadeIn(t[3]), FadeIn(chu("Type 1 ÷ √3. Do not round the node.", 40, LUC).move_to([0, -2.4, 0])), td="Rounding the node", nghi=0.8)
        self.nho([r"x = \dfrac{a+b}{2} \pm \dfrac{b-a}{2}\cdot\dfrac{1}{\sqrt3}", r"\int_a^b f\,dx \approx \dfrac{b-a}{2}\,\big(f(x_1) + f(x_2)\big)", r"\text{exact up to degree } 3"],
                 "To recap. ^Go from the middle, by half the length over root 3. ^Add the two values, times half the length. ^Two points, and exact for every cubic.")
        self.luyen([r"\int_1^2 \frac{dx}{x}"], "Use the two-point Gauss rule, then compare with ln 2.", "Your turn. Use two Gauss points on this integral, and compare with the logarithm of 2.")
