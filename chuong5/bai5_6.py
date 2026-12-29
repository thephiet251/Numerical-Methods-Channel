import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="5.6", ten="Second-order equations: a real pendulum",
    bia=("A real", "pendulum", "second-order equations", r"\theta'' + 10\sin\theta = 0"),
    mo_ta="A pendulum with a big swing has no simple formula. Turn the second-order equation into a system, take two steps, and compare with the textbook cosine. Then see how a small error in the period puts you on the wrong side.",
    luyen="θ″ + 10 sin θ = 0, θ(0) = 0.5, θ′(0) = 0, h = 0.1. Use improved Euler to find θ(0.2) and θ′(0.2).",
    dap_an="(0.476029, −0.479426), then θ(0.2) ≈ 0.405174 and θ′(0.2) ≈ −0.916117.",
    the="pendulum, second order differential equation, system of equations, period, numerical simulation")

from math import cos, pi, sin, sqrt


def con_lac(T, h=.005):
    """θ(t) bằng RK4 với bước rất nhỏ."""
    F = lambda Y: np.array([Y[1], -10 * sin(Y[0])])
    Y, ra = np.array([1., 0]), [1.]
    for _ in range(int(round(T / h))):
        a = h * F(Y)
        b = h * F(Y + a / 2)
        c = h * F(Y + b / 2)
        d = h * F(Y + c)
        Y = Y + (a + 2 * b + 2 * c + d) / 6
        ra.append(Y[0])
    return np.array(ra), h


TH, H = con_lac(6.6)
that = lambda t: float(np.interp(t, np.arange(len(TH)) * H, TH))
i = [k for k in range(1, len(TH)) if TH[k - 1] > 0 >= TH[k]]
Tk = (i[1] - i[0]) * H
assert abs(Tk - 2.1187) < .01 and abs(2 * pi / sqrt(10) - 1.9869) < 1e-4 and abs(that(.2) - .834867) < 1e-5


class Bai5_6(Bai):
    def construct(self):
        self.mo("A real pendulum", [r"\theta'' + 10\sin\theta = 0", r"\theta(0) = 1,\qquad \theta'(0) = 0"],
                "In physics class, the pendulum is a cosine. But that is only true for tiny swings. Here we let it go from 1 radian, about 57 degrees. There is no simple formula for that.")
        self.bang(rong=6.6)
        goc, l = np.array([2.9, 1.9, 0]), 3.8
        vi = lambda a: goc + l * np.array([sin(a), -cos(a), 0])
        day = Line(goc, vi(1), color=MUC, stroke_width=5)
        qua = Dot(vi(1), radius=0.24, color=DO)
        thang = DashedLine(goc, vi(0), color=NHAT, stroke_width=3)
        cung = Arc(1.1, -pi / 2, 1, arc_center=goc, color=CAM, stroke_width=4)
        self.canh("Our methods only know first derivatives. ^So give the speed its own name, omega. ^Then theta prime is omega. ^And omega prime comes from the equation. ^One second-order equation has become two first-order equations.",
                  [FadeIn(VGroup(thang, day, qua, cung, MathTex(r"\theta", font_size=44, color=CAM).move_to(goc + 1.45 * np.array([sin(.5), -cos(.5), 0]))))], (r"\omega = \theta'", CAM), (r"\theta' = \omega", XANH), (r"\omega' = -10\sin\theta", XANH), r"\theta(0) = 1,\quad \omega(0) = 0", td="Give the speed a name", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.42, co=56)
        self.canh("Start with Euler, and h equal to 0.1. ^First step: the angle does not move yet, but the speed becomes −0.841471. ^Second step: now the angle is 0.915853.",
                  r"\theta_{k+1} = \theta_k + 0.1\,\omega_k,\qquad \omega_{k+1} = \omega_k - \sin\theta_k", r"\theta_1 = 1,\qquad \omega_1 = -\sin 1 = -0.841471", (r"\theta_2 = 1 - 0.1\cdot 0.841471 = 0.915853", CAM), td="Two steps of Euler", nghi=0.8)
        self.canh("Improved Euler gives 0.832879. ^The true value is 0.834867. ^So once again, looking twice pays off.",
                  (r"\text{improved Euler: } \theta(0.2) \approx 0.832879", XANH), (r"\text{true value: } \theta(0.2) = 0.834867", LUC), None, nghi=0.8)
        self.het_hinh()
        self.bang_rong(co=56)
        D = DoThi((0, 6.6), (-1.15, 1.15), khung=(-6.0, 6.2, -3.4, 0.9), so=(1, 2, 3, 4, 5, 6), nhan_x="t")
        self.canh("Now let the computer take many small steps. ^This is the real pendulum. ^And this is the cosine from the textbook. ^At first they agree. But the real one is slower, and after three swings they are clearly apart. ^The real period is 2.119 seconds. The textbook formula says 1.987.",
                  FadeIn(D.hinh), Create(D.cong(that, LUC, x=(0, 6.55))), Create(D.cong(lambda t: cos(sqrt(10) * t), DO, x=(0, 6.55), day=4)), None, [(r"T_{\text{real}} = 2.119\ \text{s},\qquad T_{\text{cosine}} = \tfrac{2\pi}{\sqrt{10}} = 1.987\ \text{s}", MUC)], td="Real pendulum or cosine?", nghi=0.9)

        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("One warning about rounding. The period is 2.1187 seconds. ^Say you round it to 2.1. That is off by only 0.02. ^But the error is repeated in every swing. ^After 50 swings, it adds up to almost one second. ^That is nearly half a period. You would look for the pendulum on the wrong side.",
                  r"T = 2.1187\ldots\ \text{s}", (r"T \approx 2.1:\quad \text{error } 0.0187\ \text{s}", CAM), None, (r"50\cdot 0.0187 = 0.935\ \text{s}", DO), (r"\tfrac12\,T = 1.06\ \text{s}", DO), td="Rounding the period", nghi=0.8)
        self.canh("Whenever something repeats many times, a small rounding error repeats, too. ^Keep more digits than you think you need.",
                  None, ("#What repeats, adds up.", LUC), nghi=0.8)
        self.nho([r"\omega = \theta' \;\Rightarrow\; \theta' = \omega,\quad \omega' = -10\sin\theta", "#One second-order equation = two first-order equations.", "#An error that repeats adds up."],
                 "To recap. ^Give the first derivative its own name. ^You get a system, and you know how to solve it. ^And an error that repeats adds up.")
        self.luyen([r"\theta'' + 10\sin\theta = 0", r"\theta(0) = 0.5,\quad \theta'(0) = 0,\quad h = 0.1"], "Use improved Euler to find θ(0.2) and θ′(0.2).", "Your turn. Take two steps of improved Euler, starting from 0.5.")
