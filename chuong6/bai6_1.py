import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="6.1", ten="Heat equation: the explicit scheme by hand",
    bia=("Heat in a rod", "by hand", "the explicit scheme", r"u_t = u_{xx}"),
    mo_ta="A metal rod is hot in the middle and its ends are kept cold. Follow the temperature in time with one simple rule: a weighted average of three neighbours. And see why averages keep rounding errors small.",
    luyen="u_t = u_xx, ends at 0, start 4x(1 − x), h = 0.25, k = 0.025. Find the temperatures at t = 0.025 and t = 0.05.",
    dap_an="λ = 0.4. Start (0.75, 1, 0.75), then (0.55, 0.8, 0.55), then (0.43, 0.6, 0.43).",
    the="heat equation, explicit scheme, finite differences, partial differential equations, ftcs")

U = [(.5, 1)]
R = [(.5, 1)]
for _ in range(4):
    a, b = U[-1]
    U.append((.2 * a + .4 * b, .8 * a + .2 * b))
    a, b = R[-1]
    R.append((round(.2 * a + .4 * b, 2), round(.8 * a + .2 * b, 2)))
assert np.allclose(U[1:], [(.5, .6), (.34, .52), (.276, .376), (.2056, .296)]) and R[4] == (.21, .3)


class Bai6_1(Bai):
    def construct(self):
        self.mo("Heat in a rod", [r"u_t = u_{xx},\qquad 0 < x < 1", r"u(0,t) = u(1,t) = 0"],
                "A metal rod is hot in the middle, and both ends are kept at zero. How does the temperature change? This is the heat equation, and we can solve it by hand.")
        self.bang(rong=5.9)
        D = DoThi((-0.05, 1.1), (0, 1.15), so=(0.25, 0.5, 0.75, 1))
        X = (0, .25, .5, .75, 1)
        hinh = lambda u, m, cham=True: D.gap_khuc(list(zip(X, (0, u[0], u[1], u[0], 0))), m, 5, cham)
        self.canh("Here is the temperature at the start. ^We follow it only at a few points, a quarter apart. ^And only at certain times, 0.025 apart. ^So we have a grid: x goes to the right, and time goes step by step.",
                  [FadeIn(D.hinh), Create(hinh(U[0], DO))], r"h = 0.25", r"k = 0.025", r"u_{i,j} \approx u(x_i,\ t_j)", td="A grid", nghi=0.7)
        self.canh("Replace the derivatives by differences. ^In time, a simple step forward. ^In space, the second difference. ^Everything is controlled by one number, lambda.",
                  "~" + r"u_t = u_{xx}", r"\frac{u_{i,j+1} - u_{i,j}}{k} =", r"\qquad \frac{u_{i-1,j} - 2u_{i,j} + u_{i+1,j}}{h^2}", (r"\lambda = \frac{k}{h^2} = \frac{0.025}{0.0625} = 0.4", LUC), td="Differences", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("Solve for the new value. ^It is a weighted average of three old values: the left neighbour, the point itself, and the right neighbour. ^With lambda 0.4, the weights are 0.4, 0.2 and 0.4. ^They add up to 1.",
                  (r"u_{i,j+1} = \lambda\,u_{i-1,j} + (1 - 2\lambda)\,u_{i,j} + \lambda\,u_{i+1,j}", XANH), None, (r"\text{new} = 0.4\cdot\text{left} + 0.2\cdot\text{middle} + 0.4\cdot\text{right}", LUC), r"0.4 + 0.2 + 0.4 = 1", td="A weighted average", nghi=0.8)
        self.het_hinh()
        ha = ["t", "0", "0.25", "0.5", "0.75", "1"]
        s = lambda v: f"{v:g}" if v in (.5, 1, .6) else f"{v:.4g}"
        t = self.bang_so(ha, [[f"{.025 * j:g}", "0", s(U[j][0]), s(U[j][1]), s(U[j][0]), "0"] for j in range(5)], (1.8, 1.5, 2, 2, 2, 1.5), x=-5.4, co=50, cao=0.75)
        self.bang_rong(y=-2.35, co=50, buff=0.25)
        self.canh("Start with the first row. ^At 0.25: 0.4 times 0, plus 0.2 times 0.5, plus 0.4 times 1. That is 0.5. ^In the middle: 0.4 times 0.5, plus 0.2, plus 0.4 times 0.5. That is 0.6. ^The rod is symmetric, so the right side is the same. ^The next rows work the same way.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(t[2][0]), FadeIn(t[2][1]), FadeIn(t[2][5]), FadeIn(t[2][2]), r"0.4\cdot 0 + 0.2\cdot 0.5 + 0.4\cdot 1 = 0.5"], [FadeIn(t[2][3]), r"0.4\cdot 0.5 + 0.2\cdot 1 + 0.4\cdot 0.5 = 0.6"], FadeIn(t[2][4]), [FadeIn(t[k]) for k in (3, 4, 5)], td="Row by row", nghi=0.9)
        self.het_hinh()
        self.bang(rong=5.9)
        self.canh("Look at the picture. ^The peak falls quickly, and the curve becomes smooth. ^No value is ever hotter than before, or below 0. That is how real heat behaves. ^At time 0.1, we get 0.296 in the middle. The true value is 0.302.",
                  [FadeIn(D.hinh), Create(hinh(U[0], DO))], [Create(hinh(U[1], CAM)), Create(hinh(U[2], TIM)), Create(hinh(U[4], XANH))], None, [r"u(0.5,\ 0.1) \approx 0.296", (r"\text{true: } 0.3021", LUC)], td="What happens?", nghi=0.8)

        self.het_hinh()
        t = self.bang_so(["t", r"\text{all digits}", r"\text{rounded to 2 decimals}"], [[f"{.025 * j:g}", f"{U[j][0]:.4f},\\ {U[j][1]:.4f}", f"{R[j][0]:.2f},\\ {R[j][1]:.2f}"] for j in range(1, 5)], (1.8, 4, 4.8), x=-5.3, co=52, cao=0.8)
        self.canh("Now round every value to two decimals. Does the error grow from row to row? ^Hardly. After four steps, 0.2056 became 0.21, and 0.296 became 0.30. ^The reason is the average. An average of three errors is never bigger than the biggest one. ^Each row can only add its own new rounding, at most 0.005.",
                  [FadeIn(r) for r in t], None, None, FadeIn(MathTex(r"|\text{error after } j \text{ steps}| \le j\cdot 0.005", font_size=56, color=LUC).move_to([0, -2.4, 0])), td="Rounding: averages are safe", nghi=0.9)
        self.nho([r"\lambda = \dfrac{c^2k}{h^2}", r"u_{i,j+1} = \lambda u_{i-1,j} + (1-2\lambda)u_{i,j} + \lambda u_{i+1,j}", "#An average does not magnify errors."],
                 "To recap. ^First compute lambda. ^Then each new value is an average of three old ones. ^And an average does not magnify errors. But this is only true while all the weights are positive. More about that in the next video.")
        self.luyen([r"u_t = u_{xx},\qquad u(x,0) = 4x(1-x)", r"h = 0.25,\qquad k = 0.025"], "The ends stay at 0. Find the temperatures at t = 0.025 and t = 0.05.", "Your turn. The ends stay at zero. Compute two rows.")
