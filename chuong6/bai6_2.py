import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="6.2", ten="Why the explicit scheme explodes when λ > 1/2",
    bia=("From fine", "to explosion", "when λ is above 1/2", r"\lambda = \frac{c^2k}{h^2} \le \frac12"),
    mo_ta="The same rod, a slightly bigger time step, and the temperature goes negative, then wild. Find the reason in one coefficient, and see how a rounding error of 10⁻¹⁶ destroys a perfect calculation after 34 steps.",
    luyen="u_t = 2u_xx on (0, 1), h = 0.1. What is the largest stable time step k? How many steps do you need to reach t = 1?",
    dap_an="λ = 2k/0.01 ≤ 1/2, so k ≤ 0.0025. You need 400 steps.",
    the="stability, explicit scheme, heat equation, cfl condition, round-off error growth, finite differences")


def chay(l, n, N=10):
    u = np.array([1 - abs(1 - 2 * i / N) for i in range(N + 1)])
    for _ in range(n):
        u[1:-1] = l * u[:-2] + (1 - 2 * l) * u[1:-1] + l * u[2:]
    return u


V = [(.5, 1)]
for _ in range(7):
    a, b = V[-1]
    V.append((-a + b, 2 * a - b))
assert V[7] == (49.5, -70) and 1e-16 * 3**34 > 1 and 1e-16 * 3**30 < .03


class Bai6_2(Bai):
    def construct(self):
        self.mo("The same rod, a bigger step", [r"u_t = u_{xx},\qquad h = 0.25", r"k = 0.025 \;\to\; k = 0.0625"],
                "The explicit scheme worked nicely. So let's save time, and take bigger steps. What could go wrong?")
        o = lambda v: (f"{v:g}", DO if v < 0 or v > 1 else MUC)
        t = self.bang_so([r"\text{step}", *map(str, range(8))], [["u(0.25)", *[o(a) for a, _ in V]], ["u(0.5)", *[o(b) for _, b in V]]], (2, *[1.32] * 8), x=-6.3, y=-0.7, co=48, cao=0.95)
        self.bang_rong(y=2.2, buff=0.35)
        self.canh("Now lambda is 1. ^The weights are 1, −1 and 1. ^After one step, the hottest point drops to 0. ^Then we get negative temperatures. ^Then −70. No rod in the world does that.",
                  r"\lambda = \frac{0.0625}{0.0625} = 1", (r"u_{\text{new}} = \text{left} - \text{middle} + \text{right}", XANH), [FadeIn(t[0][:3]), FadeIn(t[0][-1]), *[FadeIn(t[k][j]) for k in (1, 2) for j in (0, 1, 2)]], [FadeIn(t[0][3:5]), *[FadeIn(t[k][j]) for k in (1, 2) for j in (3, 4)]], [FadeIn(t[0][5:9]), *[FadeIn(t[k][j]) for k in (1, 2) for j in range(5, 9)]], td="Try it", nghi=0.9)
        self.het_hinh()
        self.bang(rong=5.9)
        D = DoThi((-0.05, 1.1), (-0.9, 1.15), so=(1,))
        X = [i / 10 for i in range(11)]
        self.canh("Here is a finer grid, with ten parts. ^Lambda is 0.4: after 8 steps, a smooth curve. ^Now lambda is 0.6. Only a little more. After 8 steps, teeth appear. ^And they keep growing.",
                  FadeIn(D.hinh), [Create(D.gap_khuc(list(zip(X, chay(.4, 8))), LUC)), (r"\lambda = 0.4", LUC)], [Create(D.gap_khuc(list(zip(X, chay(.6, 8))), DO)), (r"\lambda = 0.6", DO)], None, td="Teeth", nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("The reason is the middle weight, 1 minus 2 lambda. ^When lambda is above one half, it is negative. ^Then the new value is not an average any more. ^A hot point gives away more heat than it has, and becomes colder than its neighbours. ^So the condition is: lambda at most one half.",
                  (r"u_{i,j+1} = \lambda u_{i-1,j} + (1 - 2\lambda)u_{i,j} + \lambda u_{i+1,j}", XANH), (r"\lambda > \tfrac12 \;\Rightarrow\; 1 - 2\lambda < 0", DO), None, None, (r"\lambda = \frac{c^2k}{h^2} \le \frac12 \;\Longleftrightarrow\; k \le \frac{h^2}{2c^2}", LUC), td="The middle weight", nghi=0.8)
        self.canh("Look at the price. ^Half the h means a quarter of the k. So four times as many steps.",
                  None, r"h \to \tfrac h2 \;\Rightarrow\; k \to \tfrac k4", nghi=0.8)

        self.het_hinh()
        self.bang_rong(buff=0.42, co=56)
        self.canh("Now the role of rounding. Suppose the errors alternate: plus, minus, plus, minus. ^One step multiplies them by 1 minus 4 lambda. ^For 0.4, that is −0.6. The error dies. ^For 0.6, it is −1.4. ^For 1, it is −3. Every step makes the error three times bigger.",
                  r"+\varepsilon,\ -\varepsilon,\ +\varepsilon,\ -\varepsilon,\ \ldots", (r"\varepsilon \;\to\; (1 - 4\lambda)\,\varepsilon", XANH), (r"\lambda = 0.4:\quad -0.6", LUC), (r"\lambda = 0.6:\quad -1.4", CAM), (r"\lambda = 1:\quad -3", DO), td="Rounding: the seed of the explosion", nghi=0.8)
        self.het_hinh()
        t = self.bang_so([r"\text{step}", r"\text{largest computed } u", r"\text{true value}"], [["10", "0.357", "0.373"], ["20", "0.127", "0.139"], ["30", "0.05", "0.05"], ["40", (r"\approx 10", DO), "0.019"], ["50", (r"\approx 10^{5}\text{ to } 10^{6}", DO), "0.007"]], (1.8, 5, 3), x=-4.9, co=52, cao=0.78)
        self.canh("Here is a perfectly smooth start, a sine, with lambda equal to 1. ^For 30 steps, everything looks fine. ^Then, suddenly, it explodes. ^The start had no teeth. They came from rounding: the computer keeps about 16 digits, so the error is about {10⁻¹⁶|ten to the minus sixteen}. ^Times 3, 34 times, and that is bigger than 1.",
                  FadeIn(t[0]), [FadeIn(t[k]) for k in (1, 2, 3)], [FadeIn(t[4]), FadeIn(t[5])], None, FadeIn(MathTex(r"10^{-16}\cdot 3^{34} \approx 1.7", font_size=60, color=DO).move_to([0, -2.85, 0])), td="34 steps later", nghi=0.9)
        self.canh("So an unstable scheme can look perfect for a long time. ^Always check lambda before you start.", None, None, nghi=0.7)
        self.nho([r"\lambda = \dfrac{c^2k}{h^2} \le \dfrac12", r"\text{alternating errors: } \varepsilon \to (1 - 4\lambda)\,\varepsilon", "#Unstable: a tiny rounding error becomes the whole answer."],
                 "To recap. ^Keep lambda at most one half. ^Otherwise, alternating errors grow at every step. ^And then a tiny rounding error becomes the whole answer.")
        self.luyen([r"u_t = 2u_{xx},\qquad 0 < x < 1,\qquad h = 0.1"], "What is the largest stable k? How many steps to reach t = 1?", "Your turn. What is the largest stable time step here? And how many steps do you need to reach time 1?")
