import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="4.3", ten="Trapezoid and Simpson on the same integral",
    bia=("Trapezoid", "or Simpson?", "same points, same work", r"\int_0^1 \frac{dx}{1+x}"),
    mo_ta="Compute the integral of 1/(1 + x) from 0 to 1 with ten subintervals, once with trapezoids and once with Simpson's rule. Same eleven numbers, 200 times more accuracy. Then see why integration forgives rounding, while derivatives do not.",
    luyen="Compute ∫₁² dx/x with 4 subintervals, using both rules. Compare with ln 2 = 0.693147.",
    dap_an="Trapezoid 0.697024 (error 3.9·10⁻³), Simpson 0.693254 (error 1.1·10⁻⁴).",
    the="trapezoidal rule, simpson's rule, numerical integration, error estimate, composite rules")

from math import log

y = [1 / (1 + k / 10) for k in range(11)]
T = lambda y: .05 * (y[0] + 2 * sum(y[1:-1]) + y[-1])
S = lambda y: .1 / 3 * (y[0] + 4 * sum(y[1::2]) + 2 * sum(y[2:-1:2]) + y[-1])
y3 = [round(v, 3) for v in y]
assert (f"{T(y):.6f}", f"{S(y):.6f}", f"{T(y3):.6f}", f"{S(y3):.6f}") == ("0.693771", "0.693150", "0.693700", "0.693067")


class Bai4_3(Bai):
    def construct(self):
        self.mo("Two rules, one integral", [r"I = \int_0^1 \frac{dx}{1+x} = \ln 2 \approx 0.693147", r"10 \text{ subintervals}"],
                "We know this integral: it is the logarithm of 2. So it is a perfect test. Let's compute it with two rules, on the same eleven points.")
        self.bang(rong=5.9)
        f = lambda x: 1 / (1 + x)
        D = DoThi((-0.05, 1.08), (0, 1.1), so=(0.5, 1))
        gs = VGroup(*[Line(D.p(k / 10, 0), D.p(k / 10, y[k]), color=NHAT, stroke_width=2) for k in range(11)])
        self.canh("Cut the interval into ten strips. ^The trapezoid rule joins neighbouring points with straight lines. ^Every inner point belongs to two strips, so it counts twice.",
                  [FadeIn(D.hinh), FadeIn(D.to(f, 0, 1)), Create(D.cong(f, x=(0, 1.05))), FadeIn(gs)], r"h = 0.1,\quad y_k = f(0.1\,k)", (r"\frac h2\,(y_0 + 2y_1 + \cdots + 2y_9 + y_{10})", XANH), td="The two rules", nghi=0.7)
        self.canh("Simpson takes the strips in pairs, and puts a parabola on each pair. ^The weights are 1, 4, 2, 4, 2, and so on, and 1 at the end. ^So the number of strips must be even.",
                  None, (r"\frac h3\,(y_0 + 4y_1 + 2y_2 + 4y_3 + \cdots + y_{10})", CAM), None, nghi=0.8)
        self.het_hinh()
        hang = [[str(k), f"{y[k]:.6f}", (("1" if k in (0, 10) else "2"), XANH), (("1" if k in (0, 10) else "4" if k % 2 else "2"), CAM)] for k in range(11)]
        t = self.bang_so(["k", "y_k", r"\text{T}", r"\text{S}"], hang, (1, 2.4, 1.2, 1.2), x=-6.2, y=2.45, co=38, cao=0.5)
        self.bang(x=0.2, rong=6.4, y=2.2, co=54, buff=0.42)
        self.canh("Here are the eleven values. ^With the trapezoid weights, the sum is 13.875428. Times 0.05, that gives 0.693771. ^With Simpson's weights, we get 0.693150. ^Same numbers, same work. ^But the trapezoid error is 6 times {10⁻⁴|ten to the minus four}, and Simpson's is 3 times {10⁻⁶|ten to the minus six}. That is 200 times better.",
                  [FadeIn(r) for r in t], (r"I_T = 0.05\cdot 13.875428 = 0.693771", XANH), (r"I_S = \tfrac{0.1}{3}\cdot 20.794507 = 0.693150", CAM), None, [(r"|I - I_T| \approx 6.2\cdot 10^{-4}", XANH), (r"|I - I_S| \approx 3.1\cdot 10^{-6}", CAM)], td="Compute", nghi=0.9)
        assert abs(T(y) / .05 - 13.875428) < 1e-6 and abs(S(y) / (.1 / 3) - 20.794507) < 1e-6
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("On the calculator, one line does it. ^Type this, press calc, and start with A and X equal to 0. ^Then give B its weight each time: 1, 4, 2, 4, and so on.",
                  None, r"A = A + \tfrac{0.1}{3}\cdot B\cdot \tfrac{1}{1+X} \;:\; X = X + 0.1", r"B = 1,\ 4,\ 2,\ 4,\ 2,\ 4,\ 2,\ 4,\ 2,\ 4,\ 1", td="On a calculator", nghi=0.8)

        self.het_hinh()
        t = self.bang_so([r"y_k \text{ with}", r"\text{trapezoid}", r"\text{error}", r"\text{Simpson}", r"\text{error}"], [[r"\text{all digits}", "0.693771", r"6\cdot 10^{-4}", "0.693150", (r"3\cdot 10^{-6}", LUC)], [r"\text{3 decimals}", "0.693700", r"6\cdot 10^{-4}", "0.693067", (r"8\cdot 10^{-5}", DO)]], (2.7, 2.4, 2.2, 2.4, 2.2), x=-6.0, co=54, cao=1.0)
        self.bang_rong(y=-1.0, co=54, buff=0.35)
        self.canh("Now round every value to three decimals. ^The trapezoid hardly notices. Its own error is bigger than the rounding. ^But Simpson becomes 25 times worse. A good rule deserves good numbers. ^Still, nothing explodes. The weights add up to the length of the interval, ^so the result is never off by more than one rounding error, times b minus a.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2][:3]), FadeIn(t[2][3:]), r"\tfrac h3\,(1 + 4 + 2 + \cdots + 1) = b - a", (r"|\text{rounding error}| \le \varepsilon\,(b - a)", LUC), td="Rounding: integrals forgive", nghi=0.8)
        self.nho([r"I_T = \dfrac h2\,(1,\,2,\,2,\,\ldots,\,2,\,1),\quad \text{error} \sim h^2", r"I_S = \dfrac h3\,(1,\,4,\,2,\,4,\,\ldots,\,4,\,1),\quad \text{error} \sim h^4", r"\text{rounding: at most } \varepsilon\,(b-a)"],
                 "To recap. ^Trapezoid weights: 1, 2, 2, and 1. ^Simpson weights: 1, 4, 2, 4, and 1, with an even number of strips. ^And integration does not magnify rounding errors.")
        self.luyen([r"\int_1^2 \frac{dx}{x},\qquad 4 \text{ subintervals}"], "Use both rules, then compare with ln 2.", "Your turn. Use both rules with four subintervals, and compare with the logarithm of 2.")
