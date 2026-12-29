import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.6", ten="Natural cubic spline, step by step",
    bia=("Cubic spline", "step by step", "smooth through every point", r"g''(a)=g''(b)=0"),
    mo_ta="Build the natural cubic spline through (0, 1), (1, 2), (3, 0), (4, 3) and read y(2). One small system for c, then b and d. Plus: what rounding c does to a spline, and a one-line check for it.",
    luyen="x = 0, 1, 2 and y = 1, 3, 2. Build the natural cubic spline, then compute y(1.5).",
    dap_an="c₁ = −9/4, b₁ = 1/2, d₁ = 3/4, so g₁(x) = 3 + (x − 1)/2 − 9/4 (x − 1)² + 3/4 (x − 1)³ and y(1.5) ≈ 2.78125.",
    the="cubic spline, natural spline, tridiagonal system, interpolation, smooth curve")

XX, A, B, C, DD = [0, 1, 3, 4], [1, 2, 0], [13 / 8, -1 / 4, 5 / 4], [0, -15 / 8, 21 / 8], [-5 / 8, 3 / 4, -7 / 8]


def spl(x):
    k = min(max(np.searchsorted(XX, x, "right") - 1, 0), 2)
    t = x - XX[k]
    return A[k] + B[k] * t + C[k] * t * t + DD[k] * t**3


assert abs(spl(2) - .625) < 1e-12 and abs(spl(4) - 3) < 1e-12 and abs(spl(2.99999999)) < 1e-6
# làm tròn c1 = -1.9, c2 = 2.6
b0, b1, d0 = 1 + 1.9 / 3, -1 - 2 / 3 * (2.6 - 3.8), -1.9 / 3
assert abs(b1 + .2) < 1e-9 and abs(b0 + 3 * d0 + .2667) < 1e-4


class Bai3_6(Bai):
    def construct(self):
        self.mo("A smooth curve through four points", [r"\begin{array}{c|cccc} x & 0 & 1 & 3 & 4\\ \hline y & 1 & 2 & 0 & 3\end{array}", r"y(2) = \,?"],
                "Four points again. This time we want a curve that is smooth and calm, like a flexible ruler bent through the points. This is a cubic spline.")
        self.bang(rong=6.0)
        D = DoThi((-0.2, 4.3), (-0.8, 3.4), so=(1, 2, 3, 4))
        pt = [FadeIn(D.diem(a, b)) for a, b in ((0, 1), (1, 2), (3, 0), (4, 3))]
        self.canh("A spline uses a different cubic on each interval. ^The pieces meet with the same height, the same slope, and the same bending. ^And at the two ends, a natural spline does not bend at all.",
                  [FadeIn(D.hinh), *pt], [Create(D.cong(spl, m, x=(a, b))) for a, b, m in ((0, 1, XANH), (1, 3, CAM), (3, 4, LUC))], None, td="What is a spline?", nghi=0.6)
        self.canh("Each piece looks like this, starting at its left point. ^The number a is simply y. ^So we need b, c and d. The key is c. Everything else follows from it.",
                  r"g_k = a_k + b_kt + c_kt^2 + d_kt^3", r"t = x - x_k,\quad a_k = y_k", None, nghi=0.8)
        self.het_hinh()
        self.bang_rong(co=56, buff=0.4)
        self.canh("At each inner point there is one equation for c. ^h is the width of an interval: here 1, 2 and 1. ^On the right, 3 times the slope after, minus 3 times the slope before. ^Natural means that the first and the last c are 0.",
                  (r"h_{k-1}c_{k-1} + 2(h_{k-1}+h_k)c_k + h_kc_{k+1} = 3s_k - 3s_{k-1}", XANH), r"h = 1,\ 2,\ 1", r"s = \tfrac{2-1}{1},\ \tfrac{0-2}{2},\ \tfrac{3-0}{1} \;=\; 1,\ -1,\ 3", r"c_0 = c_3 = 0", td="Step 1: a system for c", nghi=0.8)
        self.canh("For the point 1: 2 times 3 is 6, and the right side is −6. ^For the point 3: the right side is 12. ^Solve this small system. ^c 1 is minus fifteen eighths, and c 2 is twenty-one eighths.",
                  None, ["~" + he("6c_1 & + 2c_2 & = -6", "2c_1 & + 6c_2 & = 12")], None, (r"c_1 = -\tfrac{15}8,\qquad c_2 = \tfrac{21}8", LUC), nghi=0.9)
        self.het_hinh()
        t = self.bang_so(["k", "a_k", "b_k", "c_k", "d_k"], [["0", "1", r"\tfrac{13}8", "0", r"-\tfrac58"], ["1", "2", r"-\tfrac14", r"-\tfrac{15}8", r"\tfrac34"], ["2", "0", r"\tfrac54", r"\tfrac{21}8", r"-\tfrac78"]], (1.2, 1.9, 2.2, 2.2, 2.2), x=-4.9, y=0.3, co=62, cao=1.05)
        self.bang_rong(co=54, buff=0.3)
        self.canh("Now b and d. ^d is the change of c, over 3 h. ^b is the slope, minus a small correction. ^For the middle piece: b is minus one quarter, and d is three quarters. ^The other rows go the same way.",
                  None, r"d_k = \frac{c_{k+1}-c_k}{3h_k},\qquad b_k = s_k - \frac{h_k}{3}(c_{k+1}+2c_k)", [FadeIn(t[0]), *[FadeIn(t[k][j]) for k in (1, 2, 3) for j in (0, 1, 3)]], [FadeIn(t[2][2]), FadeIn(t[2][4])], [FadeIn(t[k][j]) for k in (1, 3) for j in (2, 4)], td="Step 2: b and d", nghi=0.8)
        self.het_hinh()
        self.bang(rong=6.0)
        self.canh("The point 2 lies in the middle interval, so t is 1. ^Just add the four numbers of row 1. ^y at 2 is about 0.625.",
                  [FadeIn(D.hinh), *pt, *[FadeIn(D.cong(spl, m, x=(a, b))) for a, b, m in ((0, 1, XANH), (1, 3, CAM), (3, 4, LUC))], r"t = 2 - 1 = 1"], r"g_1 = 2 - \tfrac14 - \tfrac{15}8 + \tfrac34", [(r"y(2) \approx \tfrac58 = 0.625", LUC), FadeIn(D.diem(2, .625, LUC))], td="Step 3: read the value", nghi=0.9)

        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("What if you round c to one decimal: −1.9 and 2.6? ^The curve still passes through every point. So checking the points tells you nothing. ^But look at the slope at 1. ^The first piece arrives with slope −0.267. ^The second one leaves with slope −0.2. ^They no longer match. The curve has a tiny corner.",
                  r"c_1 = -1.9,\qquad c_2 = 2.6", "#Still passes through every point!", None, r"g_0'(1) = b_0 + 3d_0 = -0.267", r"g_1'(1) = b_1 = -0.200", ("#A hidden corner at x = 1.", DO), td="Rounding: a hidden corner", nghi=0.8)
        self.canh("So keep fractions for c. ^And check with the slope. With the fractions, both sides give minus one quarter.",
                  None, (r"\tfrac{13}8 - \tfrac{15}8 = -\tfrac14 = b_1", LUC), nghi=0.8)
        self.nho([r"\text{solve for } c,\quad c_0 = c_n = 0", r"d_k = \dfrac{c_{k+1}-c_k}{3h_k},\quad b_k = s_k - \dfrac{h_k}{3}(c_{k+1}+2c_k)", r"\text{check: } g_{k-1}'(x_k) = b_k"],
                 "To recap. ^Solve the system for c. ^Then compute d and b. ^And check that the slopes match at the joints.")
        self.luyen([r"\begin{array}{c|ccc} x & 0 & 1 & 2\\ \hline y & 1 & 3 & 2\end{array}"], "Build the natural spline, then compute y(1.5).", "Your turn. Build the natural spline, then compute y at 1.5.")
