import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="4.4", ten="How many subintervals do you need?",
    bia=("How many", "subintervals?", "decide before you compute", r"\frac{M_2(b-a)}{12}h^2 \le 10^{-3}"),
    mo_ta="Before you compute ∫₁² ln x dx, decide how many subintervals guarantee an error below 10⁻³. Trapezoid and Simpson, which way to round, and how many decimals each function value needs.",
    luyen="∫₀¹ e^(x²) dx with error at most 10⁻³. How many subintervals for the trapezoid rule? For Simpson? (M₂ = 6e, M₄ = 76e)",
    dap_an="Trapezoid: h ≤ 0.0271, n ≥ 36.9, so n = 37. Simpson: h ≤ 0.1718, 2n ≥ 5.83, so 6 subintervals.",
    the="number of subintervals, error bound, trapezoidal rule, simpson's rule, numerical integration")

from math import e, log, sqrt

n = 10
T = .1 * (log(2) / 2 + sum(log(1 + k / 10) for k in range(1, 10)))
assert f"{T:.6f}" == "0.385878" and sqrt(.012) > .1095 and 9.12 < 1 / sqrt(.012) < 9.13
hS = (180e-3 / 6)**.25
assert .416 < hS < .4162 and 2.40 < 1 / hS < 2.41
assert 36.8 < sqrt(6 * e / 12e-3) < 36.9 and 5.8 < (76 * e / 180e-3)**.25 < 5.83


class Bai4_4(Bai):
    def construct(self):
        self.mo("Decide before you compute", [r"\int_1^2 \ln x\,dx", r"\text{error} \le 10^{-3}"],
                "How many strips do we need for three correct decimals? You can answer that before you compute anything.")
        self.bang_rong(buff=0.42)
        self.canh("For the trapezoid rule, the error is at most this. ^M 2 is the largest size of the second derivative. ^For the logarithm, that is 1 over x squared, and on this interval, it is at most 1.",
                  (r"|I - I_T| \le \frac{M_2(b-a)}{12}\,h^2", XANH), r"M_2 = \max |f''(x)|", r"|f''(x)| = \frac{1}{x^2} \le 1 \;\Rightarrow\; M_2 = 1", td="The error bound", nghi=0.8)
        self.canh("Now ask for {10⁻³|ten to the minus three}. ^h squared is at most 0.012. ^So h is at most 0.1095. ^And n, which is 1 over h, is at least 9.13. ^So we take ten strips.",
                  "~" + r"\frac{h^2}{12} \le 10^{-3}", r"h^2 \le 0.012", r"h \le 0.1095", r"n = \frac{b-a}{h} \ge 9.13", (r"n = 10", LUC), td="Solve for n", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("With ten strips, the trapezoid rule gives 0.385878. ^The exact value is 0.386294. ^The error is 0.0004, below the limit, as promised.",
                  r"I_T = 0.385878", r"I = 2\ln 2 - 1 = 0.386294\ldots", (r"|I - I_T| \approx 4.2\cdot 10^{-4} \le 10^{-3}", LUC), td="Check", nghi=0.8)
        self.canh("What about Simpson? ^Its bound uses the fourth derivative, at most 6 here. ^h can be as large as 0.416. ^That means at least 2.4 strips. ^But Simpson needs an even number, so we take 4. ^Four strips instead of ten.",
                  None, "~" + r"\frac{M_4(b-a)}{180}\,h^4 = \frac{6}{180}\,h^4 \le 10^{-3}", r"h \le 0.416", r"\frac{b-a}{h} \ge 2.41", (r"4 \text{ subintervals (even!)}", LUC), None, td="With Simpson", nghi=0.8)

        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("Notice which way we rounded. ^h goes down: 0.1095, not 0.11. ^n goes up: 10, not 9. ^For Simpson, up to the next even number. ^Round the other way, and the guarantee is gone.",
                  None, (r"h \le 0.10954\ldots \;\to\; 0.1095 \;\downarrow", XANH), (r"n \ge 9.13 \;\to\; 10 \;\uparrow", XANH), (r"2n \ge 2.41 \;\to\; 4 \;\uparrow", XANH), None, td="Rounding: h down, n up", nghi=0.8)
        self.canh("And how many decimals does each logarithm need? ^With ten strips, the method may use up to 0.00084 of our 0.001. ^Only 0.00016 is left for rounding. ^Three decimals could cost 0.0005. Too much. ^Four decimals cost 0.00005. That fits.",
                  None, "~" + r"\text{method} \le 0.00084", r"0.001 - 0.00084 = 0.00016", (r"\text{3 decimals: } \varepsilon = 0.0005", DO), (r"\text{4 decimals: } \varepsilon = 0.00005", LUC), td="Rounding: share the error", nghi=0.9)
        self.nho([r"\dfrac{M_2(b-a)}{12}h^2 \le \text{limit},\qquad \dfrac{M_4(b-a)}{180}h^4 \le \text{limit}", "#Round h down and n up. For Simpson, n is even.", "#Leave room for the rounding of the values."],
                 "To recap. ^Put the bound below your limit, and solve for h. ^Round h down, and n up. ^And leave some room for the rounding of the values.")
        self.luyen([r"\int_0^1 e^{x^2}dx,\qquad \text{error} \le 10^{-3}", r"M_2 = 6e,\qquad M_4 = 76e"], "How many subintervals for the trapezoid rule? For Simpson?", "Your turn. How many strips do you need here, with trapezoids, and with Simpson?")
