import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.10", ten="Temperature of a plate from its edges",
    bia=("How hot is", "the middle?", "a linear system", r"x_1=\tfrac{100+40+x_2+x_3}{4}"),
    mo_ta="You know the temperature on the edges of a metal plate. What is it inside? Each point is the average of its four neighbours. Turn that into a linear system, find the two norms of T, use the a priori and a posteriori error estimates, and solve it by Jacobi and by Gauss–Seidel on a pocket calculator.",
    luyen="All four edges are at 20, except the top edge at 60. Find x₁, …, x₄ (use symmetry).",
    dap_an="x₁ = x₂ and x₃ = x₄. 4x₁ = 60 + 20 + x₁ + x₃ and 4x₃ = 20 + 20 + x₁ + x₃ give x₁ = x₂ = 35, x₃ = x₄ = 25.",
    the="heat plate, laplace equation, jacobi method, gauss seidel, a priori error, a posteriori error, linear system application, temperature")

A = np.array([[4, -1, -1, 0], [-1, 4, 0, -1], [-1, 0, 4, -1], [0, -1, -1, 4.0]])
B, N = np.array([140, 160, 40, 60.0]), np.array([60, 65, 35, 40.0])
assert np.allclose(A @ N, B)


def lap(M, n):
    """Lặp X = M⁻¹((M − A)X + B); trả về T và các bước."""
    T, C, X = np.linalg.solve(M, M - A), np.linalg.solve(M, B), [np.zeros(4)]
    for _ in range(n):
        X.append(T @ X[-1] + C)
    return T, X


TJ, X = lap(4 * np.eye(4), 9)
TG, G = lap(np.tril(A), 6)
chuan = lambda M: (abs(M).sum(1).max(), abs(M).sum(0).max())
assert np.allclose(chuan(TJ), (0.5, 0.5)) and np.allclose(chuan(TG), (0.5, 0.625))
assert np.allclose(32 * TG, [[0, 8, 8, 0], [0, 2, 2, 8], [0, 2, 2, 8], [0, 1, 1, 4]])
cu = lambda Y, m: abs(Y[m] - Y[m - 1]).max()
c1 = lambda Y, m: abs(Y[m] - Y[m - 1]).sum()
assert cu(X, 6) > 0.5 >= cu(X, 7) and c1(X, 8) > 0.5 >= c1(X, 9)
assert cu(G, 4) > 0.5 >= cu(G, 5) and 5 / 3 * c1(G, 5) > 0.5 >= 5 / 3 * c1(G, 6)
SB = lambda d: np.log(0.5 * 0.5 / d) / np.log(0.5)
assert cu(X, 1) == 40 and c1(X, 1) == 100 and 7.32 < SB(40) < 7.33 and 8.64 < SB(100) < 8.65
tren = lambda v: f"{np.ceil(v * 1e3 - 1e-6) / 1e3:.3f}"


class Bai2_10(Bai):
    def construct(self):
        self.mo("How hot is it inside?", ["#Edges: 100 on top, 60 on the right, 0 below, 40 on the left.", r"x_1,\ x_2,\ x_3,\ x_4 = \;?\qquad \text{error} \le 0.5"],
                "The edges of a metal plate are kept at fixed temperatures. After a while, the inside settles, too. How hot is it there? We want an error of at most half a degree.")
        mau = lambda t: interpolate_color(ManimColor(XANH), ManimColor(DO), min(max(t / 100, 0), 1))
        tam, o = self.tam()
        self.canh("Put a grid on the plate. ^There are four unknown temperatures inside. ^In balance, each point has the average temperature of its four neighbours. ^For {x₁|x one}: 100 from above, 40 from the left, and two unknown neighbours.",
                  [FadeIn(tam)], [FadeIn(o[k]) for k in o], (r"\text{point} = \text{average of 4 neighbours}", CAM), (r"x_1 = \frac{100 + 40 + x_2 + x_3}{4}", XANH), td="Average of four neighbours")
        self.bang(-6.3, 6.6, 2.45, 50, 0.3)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("The other three work the same way. ^Together, they form a linear system. ^The diagonal is 4, and the others add up to 2. So the matrix is strictly diagonally dominant.",
                  None, he("4x_1 & - x_2 & - x_3 & & = 140", "-x_1 & + 4x_2 & & - x_4 & = 160", "-x_1 & & + 4x_3 & - x_4 & = 40", "& - x_2 & - x_3 & + 4x_4 & = 60"), (r"4 > 1 + 1 \text{ in every row}", LUC), td="A linear system", nghi=0.7)

        # Ma trận lặp Jacobi: hai chuẩn, a priori
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("First, Jacobi. Divide each row by 4, and T looks like this. ^Every row adds up to 2 over 4. The infinity norm is 0.5. ^Every column adds up to 2 over 4. The one norm is also 0.5. ^Below 1, so it converges from any starting point.",
                  r"T = \frac{1}{4}" + mt("0 1 1 0; 1 0 0 1; 1 0 0 1; 0 1 1 0"), (r"\text{rows: } \|T\|_\infty = \tfrac24 = 0.5", CAM), (r"\text{columns: } \|T\|_1 = \tfrac24 = 0.5", XANH), (r"q = 0.5 < 1 \;\Rightarrow\; \text{converges}", LUC), td="Jacobi: two norms of T", nghi=0.8)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("Now the a priori estimate. ^From zero, the first step is 35, 40, 10 and 15. ^Its infinity norm is 40. ^So m is at least 7.33. That is 8 steps. ^Its one norm is the sum, 100. ^Now m is at least 8.65. That is 9 steps.",
                  None, r"X^{(1)} = (35,\ 40,\ 10,\ 15)", r"\|X^{(1)} - X^{(0)}\|_\infty = 40", (r"\frac{0.5^m}{0.5}\cdot 40 \le 0.5 \;\Rightarrow\; m \ge 7.33 \;\Rightarrow\; m = 8", CAM), r"\|X^{(1)} - X^{(0)}\|_1 = 100", (r"\frac{0.5^m}{0.5}\cdot 100 \le 0.5 \;\Rightarrow\; m \ge 8.65 \;\Rightarrow\; m = 9", XANH), td="Jacobi: a priori", nghi=0.9)

        # Lặp Jacobi trên tấm, a posteriori
        self.het_hinh()
        tam, o = self.tam()
        self.play(FadeIn(tam), *[FadeIn(o[k]) for k in o], run_time=0.5)
        t = self.bang_so(["m", "x_1", "x_2", "x_3", "x_4", (r"\|\Delta X\|_\infty", CAM), (r"\|\Delta X\|_1", XANH)], [[str(m), *(f"{v + 1e-9:.2f}" for v in X[m]), (tren(cu(X, m)), LUC if m >= 7 else MUC), (tren(c1(X, m)), LUC if m >= 9 else MUC)] for m in (1, 2, 3, 4, 7, 8, 9)], (0.55, 1.05, 1.05, 1.05, 1.05, 1.35, 1.35), x=-6.45, y=2.3, co=36, cao=0.64)
        self.canh("Now iterate, with the a posteriori estimates. Here q over 1 minus q is 1, so each estimate is just the last change. ^After one step, only the edges have been felt. ^Then the heat spreads inside. ^From then on, the change halves every time. ^After step 7, the infinity norm estimate is below half a degree. ^The one norm adds up four errors. It needs 9 steps.",
                  FadeIn(t[0]), [FadeIn(t[1]), *self.moi(o, X[1], mau)], [FadeIn(t[2]), *self.moi(o, X[2], mau)], [FadeIn(t[3]), FadeIn(t[4]), *self.moi(o, X[4], mau)], [FadeIn(t[5]), *self.moi(o, X[7], mau)], [FadeIn(t[6]), FadeIn(t[7])], td="Jacobi: a posteriori", nghi=0.8)
        self.bang(-6.3, 6.6, -2.95, 46, 0.25)
        self.canh("The exact values are 60, 65, 35 and 40. ^After step 7, the true error is 0.39. The estimate was right.", [(r"\text{exact: } 60,\ 65,\ 35,\ 40", LUC), *self.moi(o, N, mau)], None, nghi=0.8)

        # Gauss–Seidel trên máy bỏ túi
        self.het_hinh()
        hang = lambda y, a, b: FadeIn(VGroup(*[MathTex(t, font_size=50, color=XANH).move_to([x, y, 0], aligned_edge=LEFT) for t, x in ((a, -6.1), (b, 1.6))]))
        self.canh("On a pocket calculator, Gauss–Seidel is easier: each new value replaces the old one. ^Type four commands in one line. ^A and B are the two upper points. ^C and D are the two lower points. ^Press CALC, enter zero for B, C and D, and keep pressing equals. One step is four presses.",
                  None, None, [hang(2.1, r"A = (140 + B + C) \div 4\;:", r"\text{new } x_1"), hang(1.2, r"B = (160 + A + D) \div 4\;:", r"\text{new } x_2")], [hang(0.3, r"C = (40 + A + D) \div 4\;:", r"\text{new } x_3"), hang(-0.6, r"D = (60 + B + C) \div 4", r"\text{new } x_4")],
                  FadeIn(MathTex(r"\boxed{\text{CALC}}\qquad B?\;\;0\;\boxed{=}\qquad C?\;\;0\;\boxed{=}\qquad D?\;\;0\;\boxed{=}", font_size=50, color=CAM).move_to([-6.1, -2.0, 0], aligned_edge=LEFT)), td="Gauss–Seidel on a calculator", nghi=0.8)
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("For the error, we need the norms of the Gauss–Seidel matrix. ^T is D minus L, inverse, times U. ^By rows, the infinity norm is 16 over 32: 0.5. ^By columns, the one norm is 20 over 32: 0.625. ^So q over 1 minus q is 1 in the infinity norm, and 5 thirds in the one norm.",
                  None, r"T = (D-L)^{-1}U = \frac{1}{32}" + mt("0 8 8 0; 0 2 2 8; 0 2 2 8; 0 1 1 4"), (r"\text{rows: } \|T\|_\infty = \tfrac{16}{32} = 0.5,\qquad \tfrac{q}{1-q} = 1", CAM), (r"\text{columns: } \|T\|_1 = \tfrac{20}{32} = 0.625,\qquad \tfrac{q}{1-q} = \tfrac53", XANH), None, td="Gauss–Seidel: two norms of T", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["m", "A = x_1", "B = x_2", "C = x_3", "D = x_4", (r"\|\Delta X\|_\infty", CAM), (r"\tfrac53\|\Delta X\|_1", XANH)], [[str(m), *(f"{v + 1e-9:.4f}" for v in G[m]), (tren(cu(G, m)), LUC if m >= 5 else MUC), (tren(5 / 3 * c1(G, m)), LUC if m >= 6 else MUC)] for m in range(1, 7)], (0.8, 2, 2, 2, 2, 1.9, 1.9), x=-6.3, co=44, cao=0.72)
        self.canh("Read the values from the calculator. ^They settle faster now. ^After step 5, the infinity norm estimate is below half a degree. Stop here. ^In the one norm, stop after step 6.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(r) for r in t[2:5]], FadeIn(t[5]), FadeIn(t[6]), td="Gauss–Seidel: a posteriori", nghi=0.8)
        dap = r",\ ".join(f"{v:.1f}" for v in G[5])
        self.canh("^This is our answer: 5 steps, instead of 7 with Jacobi.", FadeIn(MathTex(rf"X^{{(5)}} \approx ({dap})", font_size=50, color=LUC).move_to([0, -3.1, 0])), nghi=1)

        # Kết luận
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Why does this work so well? ^Each point has four neighbours, but at most two of them are unknown. The edges are exact. ^So every step cuts the error at least in half. ^There is also a quick check. ^An average is never above its largest part. So every value inside must lie between the coldest and the hottest edge.",
                  None, r"\text{4 neighbours, 2 unknown} \;\Rightarrow\; q = \tfrac24", (r"\text{each step: error} \times \tfrac12 \text{ or less}", LUC), None, (r"\text{check: } 0 \le x_k \le 100", CAM), td="Conclusion", nghi=0.9)
        self.nho([r"\text{each point} = \text{average of four neighbours}", r"q = 0.5:\quad \|X^{(m)} - \bar X\| \le \|X^{(m)} - X^{(m-1)}\|", "#Check: between the coldest and the hottest edge."],
                 "To recap. ^In balance, every point is the average of its neighbours. ^When q is one half, the last change bounds the error. ^And check that every value lies between the coldest and the hottest edge.")
        self.luyen([r"\text{top } 60,\quad \text{other edges } 20"], "Find x₁, x₂, x₃ and x₄. Symmetry helps.", "Your turn. The top edge is at 60, and the other three are at 20. Find the four temperatures. Symmetry helps.")

    def tam(self):
        """Tấm kim loại có lưới, nhiệt độ bốn cạnh và bốn nút x₁..x₄."""
        u, g = 1.45, np.array([1.85, -2.6, 0])
        p = lambda i, j: g + [i * u, j * u, 0]
        luoi = VGroup(*[Line(p(k, 0), p(k, 3)) for k in range(4)], *[Line(p(0, k), p(3, k)) for k in range(4)]).set_stroke(NHAT, 2)
        canh_ = VGroup(*[Line(a, b, color=c, stroke_width=11) for a, b, c in ((p(0, 3), p(3, 3), DO), (p(3, 0), p(3, 3), CAM), (p(0, 0), p(3, 0), XANH), (p(0, 0), p(0, 3), VANG))])
        nhan = VGroup(*[MathTex(t, font_size=44, color=c).move_to(q) for t, c, q in (("100", DO, p(1.5, 3.3)), ("60", CAM, p(3.3, 1.5)), ("0", XANH, p(1.5, -0.3)), ("40", CAM, p(-0.3, 1.5)))])
        nut = {1: p(1, 2), 2: p(2, 2), 3: p(1, 1), 4: p(2, 1)}
        o = {k: VGroup(Circle(0.34, color=MUC, stroke_width=3, fill_color=GIAY, fill_opacity=1), MathTex(f"x_{k}", font_size=36)).move_to(q).set_z_index(3) for k, q in nut.items()}
        return VGroup(luoi, canh_, nhan), o

    def moi(self, o, v, mau):
        """Thay số và màu ở bốn nút."""
        ra = []
        for k, t in zip(o, v):
            n = VGroup(Circle(0.42, color=MUC, stroke_width=3, fill_color=mau(t), fill_opacity=0.35),
                       MathTex(f"{t:.0f}" if t == int(t) else f"{t:.1f}", font_size=34)).move_to(o[k]).set_z_index(3)
            nen = Circle(0.42, stroke_width=0, fill_color=GIAY, fill_opacity=1).move_to(n).set_z_index(2.5)
            ra += [FadeOut(o[k]), FadeIn(VGroup(nen, n))]
            o[k] = VGroup(nen, n)
        return ra
