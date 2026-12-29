import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.7", ten="Clamped cubic spline: when the end slopes are known",
    bia=("Clamped", "cubic spline", "the end slopes are known", r"g'(a)=\alpha,\ g'(b)=\beta"),
    mo_ta="If you know the slope at both ends, a clamped spline uses it, and the result is usually better. Build one by hand, compare it with the natural spline on x³ and eˣ, and see how much a rounded end slope matters.",
    luyen="x = 0, 1, 2 and y = 1, 2, 5, with g′(0) = 0 and g′(2) = 4. Build the clamped spline, then compute y(0.5).",
    dap_an="c = (1, 1, 1), and both pieces are the same parabola g(x) = 1 + x², so y(0.5) = 1.25.",
    the="clamped spline, cubic spline, boundary conditions, natural spline comparison, interpolation")

g = lambda x: x + x * x - x**3 if x <= 1 else 1 - 2 * (x - 1)**2 + (x - 1)**3


def kep(y, h, a, b, t):
    """Giá trị spline ràng buộc ở x0 + t, với ba nút."""
    M = np.array([[2, 1, 0], [1, 4, 1], [0, 1, 2]]) * h
    s = [(y[1] - y[0]) / h, (y[2] - y[1]) / h]
    c = np.linalg.solve(M, [3 * s[0] - 3 * a, 3 * s[1] - 3 * s[0], 3 * b - 3 * s[1]])
    return y[0] + (s[0] - h / 3 * (c[1] + 2 * c[0])) * t + c[0] * t * t + (c[1] - c[0]) / 3 / h * t**3


ye = [1, np.exp(.5), np.e]
K = {b: kep(ye, .5, 1, b, .25) for b in (np.e, 2.72, 2.5)}
assert abs(K[np.e] - 1.283870) < 1e-6 and abs(K[2.72] - 1.283897) < 1e-6 and abs(K[2.5] - 1.280459) < 1e-6
assert abs(kep([0, 1, 8], 1, 0, 12, .5) - .125) < 1e-12


class Bai3_7(Bai):
    def construct(self):
        self.mo("The end slopes are known", [r"\begin{array}{c|ccc} x & 0 & 1 & 2\\ \hline y & 0 & 1 & 0\end{array}", r"g'(0) = 1,\qquad g'(2) = -1"],
                "Same idea as the natural spline, but now somebody tells us the slope at both ends. A road that joins two existing roads is like this. We call it a clamped spline.")
        self.bang_rong(co=56, buff=0.45)
        self.canh("The inner equation does not change. ^Only the first row and the last row are new. ^The first row uses alpha, the slope on the left. ^The last row uses beta, the slope on the right.",
                  None, None, (r"2h_0c_0 + h_0c_1 = 3(s_0 - \alpha)", XANH), (r"h_{n-1}c_{n-1} + 2h_{n-1}c_n = 3(\beta - s_{n-1})", XANH), td="Two new rows", nghi=0.8)
        self.canh("Here every h is 1, and the slopes of the table are 1 and −1. ^First row: 3 times 1 minus 1, so 0. ^Middle row: −6. ^Last row: 0 again.",
                  r"h = 1,\quad s_0 = 1,\ s_1 = -1,\quad \alpha = 1,\ \beta = -1", [he("2c_0 & + c_1 & & = 0", "c_0 & + 4c_1 & + c_2 & = -6", " & c_1 & + 2c_2 & = 0")], None, None, nghi=0.8)
        self.het_hinh()
        self.bang()
        D = DoThi((-0.2, 2.2), (-0.35, 1.35), so=(1, 2))
        self.canh("From the first and the last row, both ends are minus half of c 1. ^Put that in the middle: 3 times c 1 is −6. ^So c is 1, −2, 1. ^Then b and d come from the usual formulas.",
                  r"c_0 = c_2 = -\tfrac12c_1", r"3c_1 = -6", (r"c = (1,\ -2,\ 1)", LUC), r"b = (1,\ 0),\quad d = (-1,\ 1)", td="Solve", nghi=0.7)
        self.canh("Here are the two pieces. ^The curve leaves with slope 1, and arrives with slope −1. ^And at 0.5, y is about 0.625.",
                  [FadeIn(D.hinh), (r"g_0 = x + x^2 - x^3", XANH), (r"g_1 = 1 - 2(x-1)^2 + (x-1)^3", CAM), Create(D.cong(g, XANH, x=(0, 1))), Create(D.cong(g, CAM, x=(1, 2))), *[FadeIn(D.diem(a, b)) for a, b in ((0, 0), (1, 1), (2, 0))]],
                  [Create(D.doan((0, 0), (.45, .45), DO)), Create(D.doan((1.7, .3), (2, 0), DO))], [(r"y(0.5) \approx 0.625", LUC), FadeIn(D.diem(.5, .625, LUC))], nghi=0.9)

        self.het_hinh()
        self.bang()
        D = DoThi((-0.1, 2.1), (-1, 8.5), so=(1, 2))
        ns = lambda x: -.5 * x + 1.5 * x**3 if x <= 1 else 1 + 4 * (x - 1) + 4.5 * (x - 1)**2 - 1.5 * (x - 1)**3
        self.canh("Is it worth it? Take x cubed, at 0, 1 and 2. ^The natural spline forces the bending at the end to be 0, and that is not true for x cubed. ^At 1.5 it gives 3.94, but the true value is 3.375. ^The clamped spline, with slopes 0 and 12, gives x cubed exactly.",
                  [FadeIn(D.hinh), Create(D.cong(lambda x: x**3, LUC)), *[FadeIn(D.diem(a, a**3, MUC)) for a in (0, 1, 2)], r"f(x) = x^3"], [Create(D.cong(ns, DO, day=4)), (r"\text{natural: } g''(2) = 0", DO)], (r"\text{natural: } 3.9375", DO), (r"\text{clamped: } 3.375 = 1.5^3", LUC), td="Natural or clamped?", nghi=0.9)

        self.het_hinh()
        t = self.bang_so([r"\beta", r"e^{0.25} \approx", r"\text{change}"], [["e", "1.283870", ""], ["2.72", "1.283897", (r"3\cdot 10^{-5}", LUC)], ["2.5", "1.280459", (r"3.4\cdot 10^{-3}", DO)]], (2.4, 3.6, 3.6), x=-4.8, co=60, cao=1.0)
        self.canh("What if the end slope is rounded? Take {eˣ|e to the x} on three points, 0, 0.5 and 1. ^With the exact slope e, we get 1.283870 at 0.25. ^With 2.72, only the fifth decimal changes. ^With 2.5, the slope is off by 0.2, but the value moves by only 0.0034.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), FadeIn(t[3]), td="Rounding the end slope", nghi=0.8)
        self.canh("An error at one end fades quickly as you move away from it. ^So a slope with two or three decimals is usually enough. ^But do not invent a slope. If you do not know it, use the natural spline.",
                  None, FadeIn(chu("An error at one end fades as you move away.", 38, LUC).move_to([0, -2.4, 0])), None, nghi=0.8)
        self.nho([r"2h_0c_0 + h_0c_1 = 3(s_0-\alpha)", r"h_{n-1}c_{n-1} + 2h_{n-1}c_n = 3(\beta-s_{n-1})", "#Slopes known: clamped. Not known: natural."],
                 "To recap. ^Change the first row, ^and the last row. The rest stays the same. ^If you know the slopes, use the clamped spline.")
        self.luyen([r"\begin{array}{c|ccc} x & 0 & 1 & 2\\ \hline y & 1 & 2 & 5\end{array}", r"g'(0) = 0,\qquad g'(2) = 4"], "Build the clamped spline, then compute y(0.5).", "Your turn. Build the clamped spline, then compute y at 0.5.")
