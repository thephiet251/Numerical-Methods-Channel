import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.1", ten="Lagrange interpolation through three points",
    bia=("Lagrange", "interpolation", "three points, one parabola", r"P(x)=\sum y_k L_k(x)"),
    mo_ta="Find the parabola through (−1, 4), (1, 2) and (2, 7) without solving a system. Build the three Lagrange pieces, combine them, and check the answer on a pocket calculator. Also: why there is exactly one such polynomial, and the general formula for any number of points.",
    luyen="Find the parabola through (0, 2), (1, 3), (3, 11), then compute y(2).",
    dap_an="P(x) = x² + 2, so y(2) = 6.",
    the="lagrange interpolation, interpolating polynomial, basis polynomials, parabola through three points")

P = lambda x: 2 * x * x - x + 1
assert [P(-1), P(1), P(2), P(1.5)] == [4, 2, 7, 4]
L_ = [lambda x: (x - 1) * (x - 2) / 6, lambda x: -(x + 1) * (x - 2) / 2, lambda x: (x + 1) * (x - 1) / 3]
assert [[round(f(x), 9) + 0 for x in (-1, 1, 2)] for f in L_] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
assert all(abs(4 * L_[0](x) + 2 * L_[1](x) + 7 * L_[2](x) - P(x)) < 1e-12 for x in (-3, 0.2, 1.5, 4))


class Bai3_1(Bai):
    def construct(self):
        self.mo("Three points, one parabola", [r"\begin{array}{c|ccc} x & -1 & 1 & 2\\ \hline y & 4 & 2 & 7\end{array}", r"y(1.5) = \,?"],
                "We only know a function at three points. What is its value at 1.5? Let's find the parabola through the points, and read the value there.")
        self.bang()
        D = DoThi((-1.8, 2.5), (-0.4, 8), so=(-1, 1, 2))
        pt = [D.diem(a, b) for a, b in ((-1, 4), (1, 2), (2, 7))]
        self.canh("Here are the points. ^Exactly one parabola passes through all three. ^You could solve three equations for its coefficients. Lagrange found a way with no system at all.",
                  [FadeIn(D.hinh), *[FadeIn(p) for p in pt]], Create(D.cong(P)), None, td="One curve only", nghi=0.7)

        # Tồn tại và duy nhất
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Why exactly one? ^Suppose two parabolas P and Q pass through the three points. ^Their difference has degree at most 2, but it is zero at three different points. ^That is one root too many, so the difference is zero everywhere: P equals Q. ^In general, n plus 1 points with different x values give exactly one polynomial of degree at most n.",
                  None, r"P(x_k) = Q(x_k) = y_k,\qquad k = 0, 1, 2", r"P - Q:\ \text{degree} \le 2,\ \text{ but 3 roots}", (r"\Rightarrow\; P = Q", LUC), (r"n+1 \text{ points},\ x_k \text{ all different} \;\Rightarrow\; \text{one } P,\ \deg P \le n", CAM), td="Why exactly one?", nghi=0.9)

        # L0, L1, L2
        self.het_hinh()
        self.bang()
        D = DoThi((-1.8, 2.5), (-0.8, 2), so=(-1, 1, 2))
        self.canh("The trick is a special parabola for each point. ^This one is 1 at the first point, and 0 at the other two. ^To be 0 at 1 and 2, it needs these factors. ^To be 1 at −1, divide by the value there: −2 times −3. That is 6.",
                  FadeIn(D.hinh), [Create(D.cong(L_[0])), FadeIn(D.diem(-1, 1)), FadeIn(D.diem(1, 0, MUC)), FadeIn(D.diem(2, 0, MUC))],
                  r"(x-1)(x-2)", (r"L_0(x) = \frac{(x-1)(x-2)}{(-1-1)(-1-2)}", XANH), td="A switch for each point", nghi=0.8)
        self.het_hinh()
        self.bang_rong(co=52, buff=0.42)
        self.canh("So here is the first piece. ^For the point 1, the factors vanish at −1 and 2. Divide by 2 times −1. ^For the point 2, the factors vanish at −1 and 1. Divide by 3 times 1.",
                  (r"L_0(x) = \frac{(x-1)(x-2)}{(-1-1)(-1-2)} = \tfrac16\,(x^2-3x+2)", XANH), (r"L_1(x) = \frac{(x+1)(x-2)}{(1+1)(1-2)} = -\tfrac12\,(x^2-x-2)", CAM), (r"L_2(x) = \frac{(x+1)(x-1)}{(2+1)(2-1)} = \tfrac13\,(x^2-1)", LUC), td="All three pieces", nghi=0.8)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("With more points, the rule is the same. ^On top, one factor for every other point. ^Below, the same factors at the point itself. ^Then multiply by the y values, and add.",
                  None, None, (r"L_k(x) = \prod_{j \ne k} \frac{x - x_j}{x_k - x_j}", XANH), (r"P(x) = y_0L_0(x) + y_1L_1(x) + \cdots + y_nL_n(x)", LUC), td="The general formula", nghi=0.8)

        self.play(*self.xoa(), run_time=0.4)
        self.canh("In our problem, the y values are 4, 2 and 7. ^Put in the three pieces. ^For x squared: two thirds, minus 1, plus seven thirds, gives 2. ^For x: −2 plus 1, gives −1. ^The constant is four thirds, plus 2, minus seven thirds. That is 1. ^And this is the parabola.",
                  r"P(x) = 4L_0 + 2L_1 + 7L_2", r"= \tfrac23(x^2-3x+2) - (x^2-x-2) + \tfrac73(x^2-1)", r"x^2:\ \tfrac23 - 1 + \tfrac73 = 2", r"x:\ -2 + 1 = -1", r"1:\ \tfrac43 + 2 - \tfrac73 = 1", (r"P(x) = 2x^2 - x + 1", LUC), td="Combine", nghi=0.8)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("Now the question: y at 1.5. ^Put 1.5 into the parabola. We get 4. ^This is an approximation. The parabola replaces a function that we do not know. ^And use it only between the first and the last point. Outside, it can be far from the function.",
                  r"P(x) = 2x^2 - x + 1", (r"y(1.5) \approx P(1.5) = 4.5 - 1.5 + 1 = 4", LUC), (r"\text{approximation: } P(x) \approx y(x)", CAM), r"\text{use it for } {-1} \le x \le 2", td="The answer", nghi=0.8)

        # Bấm máy: bảng giá trị xếp theo cột
        self.het_hinh()
        lenh = VGroup(*[MathTex(t, font_size=50, color=c).move_to([x, 2.3 - 0.72 * h, 0], aligned_edge=LEFT)
                        for h, (d, b, c) in enumerate(((None, r"4(X-1)(X-2)\div 6", XANH), ("-", r"2(X+1)(X-2)\div 2", CAM), ("+", r"7(X+1)(X-1)\div 3", LUC)))
                        for t, x in ((d, -6.1), (b, -5.6)) if t])
        hang = lambda y, x, v, g, mau: VGroup(*[MathTex(t, font_size=50, color=mau).move_to([a, y, 0], aligned_edge=c) for t, a, c in ((r"\boxed{\text{CALC}}", -6.1, LEFT), ("X = ", -2.8, LEFT), (x, -0.7, RIGHT), (r"\boxed{=}", 0.0, LEFT), (v, 2.2, RIGHT), (g, 3.0, LEFT))])
        self.canh("On a pocket calculator, you do not even need to expand. Type the Lagrange form directly, in one line, with the letter X. ^Then press CALC, and enter a value for X. ^First check the three points: −1 gives 4, ^1 gives 2, ^and 2 gives 7. All correct. ^Now 1.5. The answer is 4.",
                  FadeIn(lenh), None, FadeIn(hang(-0.1, "-1", "4", r"\text{point 1}", MUC)), FadeIn(hang(-0.95, "1", "2", r"\text{point 2}", MUC)), FadeIn(hang(-1.8, "2", "7", r"\text{point 3}", MUC)), FadeIn(hang(-2.85, "1.5", "4", r"\text{answer}", LUC)), td="On a calculator", nghi=0.9)

        # Kết luận
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Why does this always work? ^At the first point, only the first piece is alive. It equals 1, and the others are 0. ^So P gives exactly the first y value. The same happens at every point. ^That is why no system of equations is needed. ^One weak side: a new point changes every piece, and you start again. Newton's form will fix that.",
                  None, r"L_0(x_0) = 1,\quad L_1(x_0) = L_2(x_0) = 0", (r"P(x_0) = y_0 \cdot 1 + y_1 \cdot 0 + y_2 \cdot 0 = y_0", LUC), None, (r"\text{new point} \Rightarrow \text{all } L_k \text{ change}", DO), td="Conclusion", nghi=0.9)
        self.nho([r"x_k \text{ all different} \Rightarrow \text{exactly one } P,\ \deg P \le n", r"L_k = 1 \text{ at } x_k,\quad 0 \text{ at the others}", r"P(x) = y_0L_0 + y_1L_1 + \cdots + y_nL_n"],
                 "To recap. ^If the x values are all different, there is exactly one polynomial through the points. ^Each piece is 1 at its own point, and 0 at the others. ^Multiply by the y values and add.")
        self.luyen([r"\begin{array}{c|ccc} x & 0 & 1 & 3\\ \hline y & 2 & 3 & 11\end{array}"], "Find the parabola, then compute y(2).", "Your turn. Find the parabola through these three points, then compute y at 2.")
