import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.5", ten="Fixed-point iteration: which form x = g(x) works?",
    bia=("Fixed-point", "iteration", "which form works?", r"x_{n} = g(x_{n-1})"),
    mo_ta="Write 5x³ − 20x + 3 = 0 as x = g(x) in three ways. Only one of them works. Test the derivative, draw the cobweb, compute the steps on a calculator, and see why a small rounding error in the middle does not spoil the answer.",
    luyen="x³ − x − 1 = 0 on [1, 2]. Which form works: x = x³ − 1 or x = ∛(x + 1)? From x₀ = 1.5, compute x₄.",
    dap_an="For x³ − 1 the derivative 3x² is at least 3, so it fails. For ∛(x + 1), |g'| ≤ 1/(3∛4) ≤ 0.211. x₁ = 1.357209, x₂ = 1.330861, x₃ = 1.325884, x₄ = 1.324939.",
    the="fixed point iteration, contraction, cobweb diagram, convergence, nonlinear equations")

g = lambda x: (5 * x**3 + 3) / 20
X = [0.75]
for _ in range(5):
    X.append(g(X[-1]))
Y = [0.26]
for _ in range(3):
    Y.append(g(Y[-1]))


class Bai1_5(Bai):
    def construct(self):
        self.mo("Which form works?", [r"5x^3 - 20x + 3 = 0 \quad\text{on } [0,1]", r"x = g(x)"],
                "Here is a method that needs almost no work. Put x alone on one side, and just keep pressing equals. But there are many ways to do that, and most of them fail.")
        self.bang_rong()
        self.canh("Here are three ways to write the same equation. ^Add x to both sides. ^Or solve for the cube. ^Or solve for 20 x.",
                  r"5x^3 - 20x + 3 = 0", (r"x = 5x^3 - 19x + 3", DO), (r"x = \sqrt[3]{\tfrac{20x - 3}{5}}", CAM), (r"x = \frac{5x^3 + 3}{20}", LUC), td="Three forms", nghi=0.7)
        t = self.bang_so([r"x_n", r"5x^3-19x+3", r"\sqrt[3]{(20x-3)/5}", r"(5x^3+3)/20"],
                         [["x_0", "0.75", "0.75", "0.75"], ["x_1", (f"{5 * .75**3 - 19 * .75 + 3:.2f}", DO), (f"{2.4 ** (1 / 3):.4f}", CAM), (f"{X[1]:.4f}", LUC)],
                          ["x_2", (f"{5 * (5 * .75**3 - 14.25 + 3)**3 - 19 * (5 * .75**3 - 14.25 + 3) + 3:.0f}", DO), (f"{((20 * 2.4 ** (1 / 3) - 3) / 5) ** (1 / 3):.4f}", CAM), (f"{X[2]:.4f}", LUC)]],
                         (1.4, 3.4, 3.8, 3.4), co=46, cao=0.85)
        self.canh("Try all three from 0.75. ^The first one jumps far away at once. ^The second one leaves the interval. ^The third one settles down.",
                  [*self.xoa(), FadeIn(VGroup(t[0], t[1], t[2][0], t[3][0]))], [FadeIn(t[2][1]), FadeIn(t[3][1])], [FadeIn(t[2][2]), FadeIn(t[3][2])], [FadeIn(t[2][3]), FadeIn(t[3][3])], td="Try them", nghi=0.8)

        self.het_hinh()
        self.bang()
        D = DoThi((0, 1), (0, 1), khung=(1.0, 6.3, -3.1, 2.2), so=(0.75,))
        self.canh("Why? Draw the line y equals x, and the curve g. ^Go up to the curve, then across to the line. ^And repeat. ^If the curve is flat, each step brings us closer. If it were steep, each step would throw us out.",
                  [FadeIn(D.hinh), Create(D.cong(lambda x: x, NHAT)), Create(D.cong(g)), FadeIn(D.nhan("y=x", 0.9, 0.9, UL, NHAT, 32)), FadeIn(D.nhan("y=g(x)", 0.93, g(.93), UP, XANH, 32, 0.25))],
                  Create(D.mang_nhen(g, .75, 1)), Create(D.mang_nhen(g, .75, 3)), None, td="The cobweb", nghi=0.7)
        self.canh("So the test is the slope of g. ^It must be below one in size, on the whole interval. ^And g must not leave the interval. ^For the third form, the slope is three quarters x squared, ^at most 0.75. That is our q. ^And g stays between 0.15 and 0.4.",
                  None, (r"|g'(x)| \le q < 1", XANH), r"g([a,b]) \subset [a,b]", r"g'(x) = \tfrac34 x^2", (r"q = 0.75", LUC), (r"g([0,1]) = [0.15,\,0.4]", LUC), td="The test", nghi=0.8)
        self.canh("The first form fails the test. ^Its slope is at least 4 in size.", (r"|15x^2 - 19| \ge 4 > 1", DO), nghi=0.8)

        self.het_hinh()
        t = self.bang_so(["n", "x_n", "|x_n - x_{n-1}|"], [[str(n), (f"{X[n]:.6f}", LUC if n == 5 else MUC), "" if n == 0 else f"{abs(X[n] - X[n - 1]):.6f}"] for n in range(6)], (1, 3, 3.4), x=-3.8, co=52, cao=0.8)
        self.canh("Now compute. Type 0.75 and equals. Then type the formula with Ans, and keep pressing equals. ^The changes shrink quickly. ^After five steps, the first six decimals hardly move. ^The root is about 0.1509.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4])], [FadeIn(t[5]), FadeIn(t[6])], None, td="Compute with Ans", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["n", r"\text{exact steps}", r"x_1 \text{ rounded}"], [[str(n), f"{X[n]:.6f}", (f"{Y[n - 1]:.6f}" if n > 1 else "0.26", CAM)] for n in range(1, 5)], (1, 3.4, 3.4), x=-3.9, co=52, cao=0.85)
        self.canh("What if you round in the middle? ^Suppose you write 0.26 instead of the full first step. ^The next step is a little off. ^But the error is multiplied by a small slope each time, ^and by step four, both columns agree to six decimals.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4]), td="Rounding in the middle", nghi=0.6)
        assert f"{X[4]:.5f}" == f"{Y[3]:.5f}"
        self.canh("A convergent iteration repairs its own rounding errors. ^But the last step cannot be repaired, so keep all the digits there.",
                  None, FadeIn(chu("Early rounding is repaired. The last step is not.", 36, LUC).move_to([0, -2.6, 0])), nghi=0.9)
        self.nho([r"|g'(x)| \le q < 1 \text{ on } [a,b]", r"g([a,b]) \subset [a,b]", "#The iteration repairs early rounding errors."],
                 "To recap. ^Choose the form where the slope of g is below one. ^Check that g stays inside the interval. ^And do not worry about small rounding errors early on.")
        self.luyen([r"x^3 - x - 1 = 0 \quad\text{on } [1,2]", r"x = x^3 - 1 \quad\text{or}\quad x = \sqrt[3]{x+1}\,?"], "Which form works? From x₀ = 1.5, compute x₄.", "Your turn. Which form works? Start from 1.5, and compute x₄.")
