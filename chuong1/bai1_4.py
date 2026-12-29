import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.4", ten="Fixed-point iteration: which form x = g(x) works?",
    bia=("Fixed-point", "iteration", "which form works?", r"x_{n} = g(x_{n-1})"),
    mo_ta="Write 5x³ − 20x + 3 = 0 as x = g(x) in three ways. Only one of them works. Watch one form explode to −7·10³⁴ and another run to the wrong root, see on the cobweb why a steep curve throws you out, test the derivative, compute the steps on a calculator, and see why a small rounding error in the middle does not spoil the answer.",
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
# Hai dạng không dùng được
g1 = lambda x: 5 * x**3 - 19 * x + 3
g2 = lambda x: np.cbrt((20 * x - 3) / 5)
P, Q, R = [0.75], [0.75], [0.15]
for _ in range(5):
    P.append(g1(P[-1])), Q.append(g2(Q[-1])), R.append(g1(R[-1]))
NG = sorted(np.roots([5, 0, -20, 3]).real)  # ba nghiệm: -2.0712, 0.1509, 1.9203
LECH = [abs(r - NG[1]) for r in R[:4]]
assert P[5] < -1e100 and 0 < NG[1] < 1 < NG[2]
assert [f"{a:.4g}" for a in P[1:5]] == ["-9.141", "-3642", "-2.415e+11", "-7.044e+34"]
assert [f"{a:.4f}" for a in Q[1:5]] == ["1.3389", "1.6816", "1.8298", "1.8870"] and f"{NG[2]:.4f}" == "1.9203"
assert [f"{a:.4f}" for a in R[1:4]] == ["0.1669", "-0.1474", "5.7844"]
assert [f"{a:.2g}" for a in LECH] == ["0.00086", "0.016", "0.3", "5.6"]
assert all(18 < LECH[i + 1] / LECH[i] < 19.5 for i in range(3))


class Bai1_4(Bai):
    def construct(self):
        self.mo("Which form works?", [r"5x^3 - 20x + 3 = 0 \quad\text{on } [0,1]", r"x = g(x)"],
                "Here is a method that needs almost no work. Put x alone on one side, and just keep pressing equals. But there are many ways to do that, and most of them fail.")
        self.bang_rong()
        self.canh("Here are three ways to write the same equation. ^Add x to both sides. ^Or solve for the cube. ^Or solve for 20 x.",
                  r"5x^3 - 20x + 3 = 0", (r"x = 5x^3 - 19x + 3", DO), (r"x = \sqrt[3]{\tfrac{20x - 3}{5}}", CAM), (r"x = \frac{5x^3 + 3}{20}", LUC), td="Three forms", nghi=0.7)
        cot1 = ["0.75", "-9.14", "-3642", r"-2.4\cdot 10^{11}", r"-7.0\cdot 10^{34}"]
        t = self.bang_so([r"x_n", r"5x^3-19x+3", r"\sqrt[3]{(20x-3)/5}", r"(5x^3+3)/20"],
                         [[f"x_{n}", (cot1[n], DO if n else MUC), (f"{Q[n]:.4f}" if n else "0.75", CAM if n else MUC), (f"{X[n]:.4f}" if n else "0.75", LUC if n else MUC)] for n in range(5)],
                         (1.4, 3.6, 3.8, 3.4), co=46, cao=0.76)
        ket = VGroup(chu("Math ERROR", 34, DO, dam=True), VGroup(chu("leaves [0, 1]", 32, CAM, dam=True), MathTex(r"\to 1.9203", font_size=42, color=CAM)).arrange(DOWN, buff=0.12),
                     VGroup(chu("settles", 32, LUC, dam=True), MathTex(r"\to 0.1509", font_size=42, color=LUC)).arrange(DOWN, buff=0.12))
        for k, x in zip(ket, (-3.0, 0.7, 4.3)):
            k.move_to([x, -2.35, 0], aligned_edge=UP)
        self.canh("Try all three from 0.75. ^Watch the first one. It jumps to −9.14. ^Then to minus 3642. ^Then to minus 240 billion. ^The next one has 35 digits, ^and one step later, the calculator gives up. Math error. This is divergence.",
                  [*self.xoa(), FadeIn(VGroup(t[0], t[1], *[t[i][0] for i in range(2, 6)]))], *[FadeIn(t[i][1], scale=1.6) for i in range(2, 6)], FadeIn(ket[0], scale=1.6), td="Try them", nghi=0.8)
        self.canh("The second one also runs away from our root. ^Every step takes it further from 0.15, and out of the interval. ^It ends at 1.92. That is a root, but not the one we want. ^Only the third one settles down inside the interval, ^at 0.1509.",
                  FadeIn(VGroup(*[t[i][2] for i in range(2, 6)]), lag_ratio=0.3), FadeIn(ket[1]), FadeIn(VGroup(*[t[i][3] for i in range(2, 6)]), lag_ratio=0.3), FadeIn(ket[2]), nghi=0.9)

        # Vì sao phân kỳ: đường cong dốc hất điểm lặp ra xa
        self.het_hinh()
        self.bang(co=46)
        D = DoThi((-0.2, 0.26), (-0.2, 0.26), khung=(1.0, 6.3, -3.1, 2.2), so=())
        r0, r1, r2 = R[:3]
        mui = Arrow(D.p(r2, r2), D.p(r2, 0.25), buff=0, color=DO, stroke_width=5, max_tip_length_to_length_ratio=0.06)
        self.canh("Why does the first form explode? Draw the line y equals x, and the curve g. They cross at the root. ^Start at 0.15, almost on the root. ^Go to the curve, then across to the line. ^The curve is steep, so the next step throws us to the other side, ^and the one after that throws us out of the picture, to 5.78.",
                  [FadeIn(D.hinh), Create(D.cong(lambda x: x, NHAT)), Create(D.cong(g1)), FadeIn(D.diem(NG[1], NG[1], LUC)), FadeIn(D.nhan("y=x", 0.235, 0.235, UL, NHAT, 32)), FadeIn(D.nhan("y=5x^3-19x+3", 0.155, -0.08, LEFT, XANH, 28, 0.16))],
                  [r"x_0 = 0.15", FadeIn(D.diem(r0, 0, CAM))],
                  [r"x_1 = 0.1669", Create(VGroup(D.doan((r0, 0), (r0, r1), DO, 5), D.doan((r0, r1), (r1, r1), DO, 5)))],
                  [r"x_2 = -0.1474", Create(VGroup(D.doan((r1, r1), (r1, r2), DO, 5), D.doan((r1, r2), (r2, r2), DO, 5)))],
                  [(r"x_3 = 5.7844", DO), GrowArrow(mui)], td="Divergence: a steep curve", nghi=0.8)
        self.canh("Look at the error. ^It was less than a thousandth. Then 0.016, then 0.3, then 5.6. ^Every step makes it about 19 times bigger.",
                  [r"\text{error } |x_n - \bar x|:", r"0.0009 \to 0.016 \to 0.3 \to 5.6"], (r"\text{about } \times 19 \text{ every step}", DO), nghi=1)

        self.het_hinh()
        self.bang()
        D = DoThi((0, 1), (0, 1), khung=(1.0, 6.3, -3.1, 2.2), so=(0.75,))
        self.canh("Now the third form. This curve is flat. ^Go up to the curve, then across to the line. ^And repeat. ^Each step brings us closer to the root.",
                  [FadeIn(D.hinh), Create(D.cong(lambda x: x, NHAT)), Create(D.cong(g)), FadeIn(D.nhan("y=x", 0.9, 0.9, UL, NHAT, 32)), FadeIn(D.nhan(r"y=\tfrac{5x^3+3}{20}", 0.86, g(.86), UP, XANH, 32, 0.35))],
                  Create(D.mang_nhen(g, .75, 1)), Create(D.mang_nhen(g, .75, 3)), FadeIn(D.diem(NG[1], NG[1], LUC)), td="Convergence: a flat curve", nghi=0.7)
        self.canh("So the test is the slope of g. ^It must be below one in size, on the whole interval. ^And g must not leave the interval. ^For the third form, the slope is three quarters x squared, ^at most 0.75. That is our q. ^And g stays between 0.15 and 0.4.",
                  None, (r"|g'(x)| \le q < 1", XANH), r"g([a,b]) \subset [a,b]", r"g'(x) = \tfrac34 x^2", (r"q = 0.75", LUC), (r"g([0,1]) = [0.15,\,0.4]", LUC), td="The test", nghi=0.8)
        self.canh("The first form fails the test. ^Its slope is at least 4 in size, and about 19 near the root.", (r"|15x^2 - 19| \ge 4 > 1", DO), nghi=0.8)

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
