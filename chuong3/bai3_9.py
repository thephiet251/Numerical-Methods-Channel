import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.9", ten="Why more points can be worse: the Runge effect",
    bia=("More points", "can be worse", "the Runge effect", r"\frac{1}{1+x^2}"),
    mo_ta="You would expect more points to give a better polynomial. For this harmless-looking function, they make it worse. See the oscillation, compare with a spline, and learn why high-degree polynomials also multiply every rounding error.",
    luyen="f(x) = 1/(1 + x²) at the nodes −1, 0, 1. Find the interpolating parabola, and compare it with f at x = 0.5 and at x = 2.",
    dap_an="P₂(x) = 1 − x²/2. At 0.5: 0.875 against 0.8. At 2 (outside the nodes): −1 against 0.2, which is useless.",
    the="runge phenomenon, high degree interpolation, spline vs polynomial, lebesgue constant, rounding error")

f5 = lambda x: 1 / (1 + 25 * x * x)


def nut(N):
    return np.linspace(-1, 1, N)


def noi_suy(N, x, f=f5):
    X = nut(N)
    return sum(f(X[k]) * np.prod([(x - X[j]) / (X[k] - X[j]) for j in range(N) if j != k]) for k in range(N))


def khuech_dai(N):
    X, xs = nut(N), np.linspace(-1, 1, 4001)
    return sum(abs(np.prod([(xs - X[j]) / (X[k] - X[j]) for j in range(N) if j != k], axis=0)) for k in range(N)).max()


assert [round(khuech_dai(5), 1), round(khuech_dai(11)), round(khuech_dai(21))] == [2.2, 30, 10987]
assert abs(noi_suy(11, .95) - 1.9236) < 1e-3 and abs(f5(.95) - .0424) < 1e-4


def spl4(x):
    """Spline tự nhiên của 1/(1+x^2) tại -2..2 (hàm chẵn)."""
    x = abs(x)
    c = [-33 / 35, 27 / 70, 0]
    y = [1, .5, .2]
    k = 0 if x < 1 else 1
    t = x - k
    return y[k] + (y[k + 1] - y[k] - (c[k + 1] + 2 * c[k]) / 3) * t + c[k] * t * t + (c[k + 1] - c[k]) / 3 * t**3


P4 = lambda x: 1 - .6 * x * x + .1 * x**4
assert abs(P4(1.5) - .15625) < 1e-12 and abs(spl4(1.5) - .3018) < 1e-4


class Bai3_9(Bai):
    def construct(self):
        self.mo("Are more points always better?", [r"f(x) = \frac{1}{1+x^2}", r"\text{polynomial or spline?}"],
                "More points, better curve. That sounds obvious. But for this smooth, harmless function, more points can make the polynomial worse.")
        self.bang(rong=5.6)
        D = DoThi((-2.1, 2.1), (-0.1, 1.1), khung=(-0.2, 6.4, -3.1, 2.2), so=(-2, -1, 1, 2))
        f = lambda x: 1 / (1 + x * x)
        self.canh("Start with five points, from −2 to 2. ^The polynomial of degree 4 goes through all of them. ^But between 1 and 2 it sags. ^At 1.5, it gives 0.156. The true value is 0.308. That is only half.",
                  [FadeIn(D.hinh), Create(D.cong(f)), *[FadeIn(D.diem(a, f(a), MUC)) for a in range(-2, 3)]], [Create(D.cong(P4, DO, day=4)), (r"P_4 = 1 - 0.6x^2 + 0.1x^4", DO)], None, [r"f(1.5) = 0.3077", (r"P_4(1.5) = 0.1563", DO)], td="Five points", nghi=0.8)
        self.canh("The natural spline on the same points gives 0.302. ^It is wrong by only 0.006. That is 25 times better.",
                  [Create(D.cong(spl4, LUC, day=4)), (r"\text{spline}(1.5) = 0.3018", LUC)], None, nghi=0.8)

        self.het_hinh()
        self.bang(rong=5.4)
        D = DoThi((-1.03, 1.03), (-0.5, 2.1), khung=(-0.6, 6.4, -3.2, 2.4), so=(-1, 1))
        self.canh("Now eleven points, on a narrower peak. ^In the middle, the polynomial is excellent. ^But near the ends it swings wildly. ^At 0.95, the function is 0.04, and the polynomial says 1.92. ^This is the Runge effect.",
                  [FadeIn(D.hinh), Create(D.cong(f5)), *[FadeIn(D.diem(a, f5(a), MUC, .07)) for a in nut(11)], r"f(x) = \frac{1}{1+25x^2}"], Create(D.cong(lambda x: noi_suy(11, x), DO, day=4)), None, [r"f(0.95) = 0.042", (r"P_{10}(0.95) = 1.924", DO)], None, td="Eleven points", nghi=0.8)
        self.canh("Even more points make the swings higher. ^The reason is that the high derivatives of this function grow very fast, faster than the factorial in the error formula can help.",
                  None, None, nghi=0.7)

        self.het_hinh()
        t = self.bang_so([r"\text{points}", r"\text{polynomial}", r"\text{spline}"], [["5", r"\times\,2.2", (r"\times\,1.4", LUC)], ["11", (r"\times\,30", CAM), (r"\times\,1.4", LUC)], ["21", (r"\times\,11\,000", DO), (r"\times\,1.4", LUC)]], (2.4, 3.8, 3.4), x=-4.8, co=62, cao=1.0)
        self.canh("There is a second danger: rounding. Suppose every y value is rounded a little. How much can that error grow between the points? ^With 5 points, by a factor of 2.2. ^With 11 points, by 30. ^With 21 equally spaced points, by almost 11 000. ^For the spline, the factor stays below 1.4, however many points you take.",
                  FadeIn(t[0]), [FadeIn(t[1][:2])], FadeIn(t[2][:2]), FadeIn(t[3][:2]), [FadeIn(r[2]) for r in t[1:]], td="Rounding errors grow, too", nghi=0.9)
        self.canh("So data with three decimals, on 21 points, could be off by more than 5 near the ends. ^That would be true even for a perfect function.",
                  FadeIn(MathTex(r"0.0005\cdot 11\,000 = 5.5", font_size=60, color=DO).move_to([0, -2.7, 0])), None, nghi=0.8)
        self.nho(["#High degree + equal spacing = wild swings at the ends.", "#The swings multiply rounding errors, too.", "#Many points? Use a spline."],
                 "To recap. ^High degree polynomials on equally spaced points swing near the ends. ^They also multiply every rounding error. ^If you have many points, use a spline.")
        self.luyen([r"f(x) = \frac{1}{1+x^2},\quad \text{nodes } -1,\ 0,\ 1"], "Find the parabola. Compare it with f at 0.5 and at 2.", "Your turn. Find the parabola through these three points. Compare it with f at 0.5, and at 2.")
