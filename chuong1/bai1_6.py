import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.6", ten="Newton's method: which end do you start from?",
    bia=("Newton's", "method", "which end first?", r"x_1 = x_0 - \frac{f(x_0)}{f'(x_0)}"),
    mo_ta="Solve x³ − 2x − 5 = 0 with Newton's method. See where the formula comes from, pick the starting point with the Fourier condition, get x₄ in a few key presses, and bound the error. Then see what happens when you start from the wrong end.",
    luyen="x³ + x − 1 = 0 on [0, 1]. Choose x₀, compute x₃, and bound its error.",
    dap_an="f'' = 6x ≥ 0 and f(1) = 1 > 0, so x₀ = 1. Then x₁ = 0.75, x₂ = 0.686047, x₃ = 0.682340. With m = f'(0) = 1, the error is at most 2.9 × 10⁻⁵.",
    the="newton's method, newton raphson, root finding, fourier condition, error bound, nonlinear equations")

f, df = lambda x: x**3 - 2 * x - 5, lambda x: 3 * x * x - 2
g, dg = lambda x: np.log(x - 1) + np.cos(x - 1), lambda x: 1 / (x - 1) - np.sin(x - 1)
X = [3.0]
for _ in range(4):
    X.append(X[-1] - f(X[-1]) / df(X[-1]))


class Bai1_6(Bai):
    def buoc_newton(self, D, k, ten=True):
        """Tiếp tuyến tại x_k rồi điểm x_{k+1} trên trục hoành."""
        t = D.tiep_tuyen(f, df, X[k])
        n = VGroup(D.diem(X[k + 1], 0, LUC))
        if ten:
            n.add(D.nhan(f"x_{k + 1}", X[k + 1], 0, DOWN, LUC))
        return t, n

    def construct(self):
        self.mo("Newton's method", [r"x^3 - 2x - 5 = 0 \quad\text{on } [2,3]", r"\text{Find } x_4 \text{ and bound its error.}"],
                "This equation has a root between two and three, but no nice formula to reach it. Newton's method gets within a millionth of it in four steps.")

        # Ý tưởng
        D = DoThi((1.86, 3.1), (-3.2, 17.5), so=())
        D.hinh.add(Line(D.p(2, 0) + DOWN * 0.07, D.p(2, 0) + UP * 0.07, color=NHAT, stroke_width=2.5), D.nhan('2', 2, 0, UP, NHAT, 28))
        c = D.cong(f)
        d0 = VGroup(D.giong(3, 16), D.diem(3, 16), D.diem(3, 0), D.nhan("x_0 = 3", 3, 0, DOWN, DO))
        t0, n1 = self.buoc_newton(D, 0)
        l1 = VGroup(D.giong(X[1], f(X[1])), D.diem(X[1], f(X[1])))
        t1, n2 = self.buoc_newton(D, 1)
        self.canh("Here is the curve. ^We want the point where it crosses the axis. ^Start at three, and go up to the curve. ^Now follow the tangent line instead of the curve, down to the axis. ^That is {x₁|x one}, and it is already much closer.",
                  [FadeIn(D.hinh), Create(c)], d0, Create(t0), FadeIn(n1), td="The idea: follow the tangent")
        self.canh("Then repeat. ^Up to the curve, ^and down the new tangent. ^Close to the root, the curve and its tangent are almost the same line. That is why it is so fast.",
                  l1, [Create(t1), FadeIn(n2)], None)

        # Công thức
        self.canh("Now the formula. ^The slope of the tangent is its height, f of {x₀|x zero}, divided by the horizontal step. ^Solve for {x₁|x one}. ^And every later step is the same.",
                  r"f'(x_0) = \frac{f(x_0)}{x_0 - x_1}", r"x_1 = x_0 - \frac{f(x_0)}{f'(x_0)}", (r"x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}", XANH), td="The formula", nghi=0.8)

        # Chọn đầu
        self.play(*[FadeOut(m) for m in (d0, t0, n1, l1, t1, n2)], *self.xoa(), run_time=0.5)
        a2 = VGroup(D.diem(2, -1, CAM), D.nhan("f(2) = -1", 2, -1, DR, CAM, 32, 0.3))
        a3 = VGroup(D.diem(3, 16, LUC), D.nhan("f(3) = 16", 3, 16, LEFT, LUC, 32))
        self.canh("Which end do we start from? ^First, the derivatives. On this interval, both are positive. ^So the curve goes up, and bends up. ^Now check the two ends. ^Start where f has the same sign as f double prime. This is the Fourier condition. ^Here that is three.",
                  [r"f'(x) = 3x^2 - 2 > 0", r"f''(x) = 6x > 0"], None, [a2, a3], r"f(x_0)\cdot f''(x_0) > 0", (r"x_0 = 3", LUC), td="Which end?", nghi=0.8)
        self.canh("^From that end, every tangent lands between the root and the last point. So the steps walk toward the root, and never jump past it.",
                  [Create(D.tiep_tuyen(f, df, 3)), FadeIn(D.diem(X[1], 0, LUC)), FadeIn(D.nhan("x_1", X[1], 0, DOWN, LUC))], nghi=0.8)

        # Tính
        self.het_hinh()
        self.bang_rong()
        self.canh("Now compute. ^Put f and its derivative into the formula. ^It simplifies to one fraction, which is quicker to type. ^From three, {x₁|x one} is fifty nine over twenty five: {2.36|two point three six}.",
                  r"x_{n+1} = x_n - \frac{x_n^3 - 2x_n - 5}{3x_n^2 - 2}", (r"x_{n+1} = \frac{2x_n^3 + 5}{3x_n^2 - 2}", XANH), (r"x_1 = \frac{2\cdot 27 + 5}{27 - 2} = \frac{59}{25} = 2.36", LUC), td="Compute", nghi=0.8)
        self.canh("On a calculator, type the starting value once. ^Three, equals. ^Then type the formula, with {Ans|answer} in place of x. ^Now every press of equals gives the next step.",
                  r"~\boxed{3}\;\;\boxed{=}", r"\frac{2\,\mathrm{Ans}^3 + 5}{3\,\mathrm{Ans}^2 - 2}\;\;\boxed{=}\;\boxed{=}\;\boxed{=}\;\boxed{=}", None, td="The fast way: let Ans repeat")
        trai, self.dong = self.dong, []
        self.bang(2.8, 3.9, 2.2, 66, 0.42)
        self.canh("^{2.36|Two point three six}. ^{2.1272|Two point one two seven two}. ^{2.0951|Two point oh nine five one}. ^And {x₄|x four} is {2.0945517|two point oh nine four five five one seven}.",
                  r"x_1 = 2.36", r"x_2 = 2.1271968", r"x_3 = 2.0951360", (r"x_4 = 2.0945517", LUC), nghi=0.8)

        # Sai số
        self.dong = trai + self.dong
        self.bang_rong()
        self.canh("How good is {x₄|x four}? ^The error is at most the size of f at {x₄|x four}, divided by m, ^where m is the smallest slope on the interval. ^The slope grows here, so its smallest value is at two. That is ten. ^Put {x₄|x four} into f. ^And the error is below {2.2 × 10⁻⁷|two point two times ten to the minus seven}.",
                  r"~|x_4 - x^*| \le \frac{|f(x_4)|}{m}", None, (r"m = \min_{[2,3]} |f'(x)| = f'(2) = 10", XANH), r"f(x_4) \approx 2.15\times 10^{-6}", (r"|x_4 - x^*| \le 2.2\times 10^{-7}", LUC), td="Bound the error", nghi=1)
        self.canh("Look at the same bound after every step. ^{0.35|Zero point three five}. ^{0.038|Zero point zero three eight}. ^Under a thousandth. ^Then under a millionth. Near the root, each step roughly doubles the number of correct digits.",
                  r"~x_1:\quad 0.35", r"x_2:\quad 0.038", r"x_3:\quad 0.00066", (r"x_4:\quad 0.00000022", LUC), td="Why it is fast", nghi=1)

        # Làm tròn
        self.canh("A word about rounding. ^Never retype a rounded step. Let {Ans|answer} carry all the digits. ^Round m down, and the bound up. The calculator says 2.15, and we wrote 2.2. ^And in the answer, write only digits you can defend. ^2.09455 adds a rounding error of about two millionths, so all five decimals are correct.",
                  r"~\text{steps: keep all digits (Ans)}", [(r"m \downarrow \qquad 2.15\times 10^{-7} \to 2.2\times 10^{-7} \uparrow", CAM)], (r"\bar x \approx 2.09455", LUC), r"\Delta \le 0.0000017 + 0.0000003 < 0.000005", td="Rounding", nghi=1)

        # Đầu sai
        self.het_hinh()
        self.bang(-6.3, 5.9, 2.45, 46, 0.3)
        E = DoThi((-1.7, 2.35), (-1.6, 1.1), khung=(-0.1, 6.5, -2.9, 2.2), so=(1,))
        cg = E.cong(g, x=(1.13, 2.3))
        ria = DashedLine(E.p(1, -1.6), E.p(1, 1.1), color=NHAT, stroke_width=3)
        cam = Rectangle(width=E.p(1, 0)[0] - E.p(-1.7, 0)[0], height=5.1, stroke_width=0, fill_color=NHAT, fill_opacity=0.13).move_to((E.p(-1.7, -1.6) + E.p(1, 1.1)) / 2).set_z_index(-4)
        x1 = 2 - g(2) / dg(2)
        self.canh("What if you start from the wrong end? ^Take this equation, on {[1.3, 2]|the interval from one point three to two}. ^Here f double prime is negative, but at two, f is positive. The signs differ. ^Start there anyway. The tangent is almost flat, ^and it lands at {−1.41|minus one point four one}. The logarithm does not even exist there. The method stops.",
                  [r"\ln(x-1) + \cos(x-1) = 0", r"\text{on } [1.3,\,2]", FadeIn(E.hinh), Create(cg)],
                  [r"f'' < 0", (r"f(2) \approx 0.54 > 0", DO), FadeIn(E.diem(2, g(2))), FadeIn(E.nhan("x_0 = 2", 2, g(2), UP, DO, 32))],
                  Create(E.tiep_tuyen(g, dg, 2)),
                  [FadeIn(E.diem(x1, 0)), FadeIn(E.nhan(r"x_1 \approx -1.41", x1, 0, DR, DO, 32)), FadeIn(ria), FadeIn(cam)], td="The wrong end", nghi=0.8, lau=1.3)
        y1 = 1.3 - g(1.3) / dg(1.3)
        self.canh("From {1.3|one point three}, the signs agree, ^and three steps give {1.39775|one point three nine seven seven five}. ^The wrong end does not always fail. But the right end always works, when both derivatives keep their signs.",
                  [(r"f(1.3) \approx -0.25 < 0", LUC), (r"x_0 = 1.3 \Rightarrow x_3 \approx 1.39775", LUC), FadeIn(E.diem(1.3, g(1.3), LUC)), FadeIn(E.nhan("1.3", 1.3, g(1.3), RIGHT, LUC, 32))], None, nghi=0.9)

        self.nho([r"x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}", r"\text{Start where } f(x_0)\cdot f''(x_0) > 0", r"|x_n - x^*| \le \frac{|f(x_n)|}{m},\quad m = \min|f'|"],
                 "To recap. ^Follow the tangent down to the axis. ^Start at the end where f and f double prime have the same sign. ^And bound the error with f of {xₙ|x n}, over the smallest slope.")
        self.luyen([r"x^3 + x - 1 = 0 \quad\text{on } [0,1]"], "Choose x₀, compute x₃, and bound its error.", "Your turn. Choose the starting end, compute x three, and bound its error.")
