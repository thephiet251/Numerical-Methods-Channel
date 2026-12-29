import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="4.5", ten="Area of a lake from its widths",
    bia=("The area", "of a lake", "from seven measurements", r"S = \int_0^{120} w(x)\,dx"),
    mo_ta="You cannot write a formula for the shore of a lake. But you can measure its width every 20 metres. Simpson's rule turns seven numbers into an area. Then the honest question: how many digits of 3493.33 m² are real?",
    luyen="A motorbike's speed at t = 0, 2, 4, …, 12 s is 0, 6.2, 11.8, 16.4, 19.6, 21.2, 22.0 m/s. How far does it go in 12 seconds?",
    dap_an="Simpson: (2/3)(0 + 4·43.8 + 2·31.4 + 22) = 173.3 m. Trapezoid: 172.4 m.",
    the="simpson's rule, area of a lake, numerical integration from data, trapezoidal rule, measurement error")

W = [0, 24, 36, 40, 38, 30, 0]
assert 4 * (24 + 40 + 30) + 2 * (36 + 38) == 524 and 20 * sum(W) == 3360
v = [0, 6.2, 11.8, 16.4, 19.6, 21.2, 22]
assert abs(2 / 3 * (v[0] + 4 * (v[1] + v[3] + v[5]) + 2 * (v[2] + v[4]) + v[6]) - 173.333) < 1e-2


class Bai4_5(Bai):
    def construct(self):
        self.mo("How big is this lake?", [r"\begin{array}{c|ccccccc} x \text{ (m)} & 0 & 20 & 40 & 60 & 80 & 100 & 120\\ \hline w \text{ (m)} & 0 & 24 & 36 & 40 & 38 & 30 & 0\end{array}"],
                "Somebody measured the width of a lake every 20 metres. There is no formula for the shore. Can we still find the area? Yes, with seven numbers.")
        X = [20 * k for k in range(7)]
        # đường bờ trơn đi qua các điểm đo
        tren, duoi = [.55 * a for a in W], [-.45 * a for a in W]
        D = DoThi((-6, 126), (-26, 30), khung=(-6.0, 6.2, -3.2, 2.3))
        bo = VMobject().set_points_smoothly([D.p(a, b) for a, b in zip(X, tren)] + [D.p(a, b) for a, b in list(zip(X, duoi))[::-1][1:-1]] + [D.p(0, 0)])
        bo.set_stroke(XANH, 5).set_fill(XANH, 0.18)
        do = VGroup(*[Line(D.p(X[k], duoi[k]), D.p(X[k], tren[k]), color=DO, stroke_width=5) for k in range(1, 6)])
        so = VGroup(*[D.nhan(str(W[k]), X[k], tren[k], UP, DO, 38) for k in range(1, 6)])
        self.canh("Here is the lake from above. ^The red lines are the widths. ^If we add up thin strips, width times a small step, we get the area. ^So the area is the integral of the width.",
                  Create(bo), [Create(do), FadeIn(so)], None, FadeIn(MathTex(r"S = \int_0^{120} w(x)\,dx", font_size=52).move_to([4.4, -3.0, 0]).set_background_stroke(color=GIAY, width=8)), td="Area = integral of the width", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["x", "0", "20", "40", "60", "80", "100", "120"], [["w", *map(str, W)], [r"\text{S}", *[(a, CAM) for a in "1424241"]]], (1.2, *[1.5] * 7), x=-5.9, co=54, cao=0.9)
        self.bang_rong(y=-0.6, co=56, buff=0.4)
        self.canh("There are six strips, an even number. So we can use Simpson. ^The weights are 1, 4, 2, 4, 2, 4, 1. ^4 times 24, plus 40, plus 30. And 2 times 36 plus 38. ^The sum is 524. ^Times 20 over 3, that is about 3493 square metres.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2]), r"S \approx \tfrac{20}{3}\,\big(0 + 4(24 + 40 + 30) + 2(36 + 38) + 0\big)", r"= \tfrac{20}{3}\cdot 524", (r"S \approx 3493\ \text{m}^2", LUC), td="Simpson", nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("Compare with trapezoids. ^They give 3360. ^That is smaller, because straight lines cut off the round parts of the shore. ^For a round lake, Simpson is the better choice.",
                  None, (r"S_T = 20\,(24 + 36 + 40 + 38 + 30) = 3360\ \text{m}^2", XANH), None, (r"S_S = 3493\ \text{m}^2", LUC), td="Trapezoids", nghi=0.8)

        self.canh("The calculator shows 3493.3333. Is that the area? ^The widths were measured to the nearest metre. Each may be off by half a metre. ^The weights add up to 120, the length of the lake. ^So the measurements alone allow an error of 60 square metres. ^Then the decimals mean nothing.",
                  "~" + r"S = 3493.3333\ldots\,?", r"|\Delta w| \le 0.5\ \text{m}", None, (r"0.5\cdot 120 = 60\ \text{m}^2", DO), None, td="Rounding: which digits are real?", nghi=0.8)
        self.canh("And the rule has its own error, too. The two rules differ by 133. ^So the honest answer is: about 3500 square metres. ^To do better, measure more widths, not more decimals.",
                  r"3493 - 3360 = 133", (r"S \approx 3500\ \text{m}^2", LUC), None, nghi=0.9)
        self.nho([r"S = \int w(x)\,dx", r"\text{Simpson: } \tfrac h3\,(1,\,4,\,2,\,4,\,2,\,4,\,1)", r"\text{error from data} \le \varepsilon\cdot \text{length}"],
                 "To recap. ^The area is the integral of the width. ^With an even number of strips, use Simpson. ^And report only the digits that your measurements can support.")
        self.luyen([r"\begin{array}{c|ccccccc} t \text{ (s)} & 0 & 2 & 4 & 6 & 8 & 10 & 12\\ \hline v \text{ (m/s)} & 0 & 6.2 & 11.8 & 16.4 & 19.6 & 21.2 & 22.0\end{array}"], "How far does the motorbike go in 12 seconds?", "Your turn. These are the speeds of a motorbike. How far does it go in 12 seconds?")
