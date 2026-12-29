import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.11", ten="Temperature of a plate from its edges",
    bia=("How hot is", "the middle?", "a linear system", r"T_1=\tfrac{100+40+T_2+T_3}{4}"),
    mo_ta="You know the temperature on the edges of a metal plate. What is it inside? Each point is the average of its four neighbours. Turn that into a linear system, iterate, and decide how many decimals a thermometer really deserves.",
    luyen="All four edges are at 20, except the top edge at 60. Find T₁, …, T₄ (use symmetry).",
    dap_an="T₁ = T₂ and T₃ = T₄. 4T₁ = 60 + 20 + T₁ + T₃ and 4T₃ = 20 + 20 + T₁ + T₃ give T₁ = T₂ = 35, T₃ = T₄ = 25.",
    the="heat plate, laplace equation, jacobi method, linear system application, temperature")

X = [np.zeros(4)]
for _ in range(7):
    a, b, c, d = X[-1]
    X.append(np.array([140 + b + c, 160 + a + d, 40 + a + d, 60 + b + c]) / 4)
D = [abs(X[m] - X[m - 1]).max() for m in range(1, 8)]
assert D[5] > 0.5 > D[6]


class Bai2_11(Bai):
    def construct(self):
        self.mo("How hot is it inside?", ["#Edges: 100 on top, 60 on the right, 0 below, 40 on the left.", r"T_1,\ T_2,\ T_3,\ T_4 = \;?"],
                "The edges of a metal plate are kept at fixed temperatures. After a while, the inside settles, too. How hot is it there?")
        u, g = 1.45, np.array([2.0, -2.6, 0])
        p = lambda i, j: g + [i * u, j * u, 0]
        luoi = VGroup(*[Line(p(k, 0), p(k, 3)) for k in range(4)], *[Line(p(0, k), p(3, k)) for k in range(4)]).set_stroke(NHAT, 2)
        canh_ = VGroup(*[Line(a, b, color=c, stroke_width=11) for a, b, c in ((p(0, 3), p(3, 3), DO), (p(3, 0), p(3, 3), CAM), (p(0, 0), p(3, 0), XANH), (p(0, 0), p(0, 3), VANG))])
        nhan = VGroup(*[MathTex(t, font_size=44, color=c).move_to(q) for t, c, q in (("100", DO, p(1.5, 3.3)), ("60", CAM, p(3.35, 1.5)), ("0", XANH, p(1.5, -0.3)), ("40", CAM, p(-0.35, 1.5)))])
        nut = {k: p(*v) for k, v in {1: (1, 2), 2: (2, 2), 3: (1, 1), 4: (2, 1)}.items()}
        mau = lambda t: interpolate_color(ManimColor(XANH), ManimColor(DO), min(max(t / 100, 0), 1))
        o = {k: VGroup(Circle(0.34, color=MUC, stroke_width=3, fill_color=GIAY, fill_opacity=1), MathTex(f"T_{k}", font_size=36)).move_to(q).set_z_index(3) for k, q in nut.items()}
        self.canh("Put a grid on the plate. ^There are four points inside. ^In balance, each point has the average temperature of its four neighbours. ^For {T₁|T one}: 100 from above, 40 from the left, and two unknown neighbours.",
                  [FadeIn(luoi), FadeIn(canh_), FadeIn(nhan)], [FadeIn(o[k]) for k in o], None, (r"T_1 = \frac{100 + 40 + T_2 + T_3}{4}", XANH), td="Average of four neighbours")
        self.bang(-6.3, 6.6, 2.45, 50, 0.3)
        self.canh("The other three work the same way. ^Together, they form a linear system. ^The diagonal is 4, and the others add up to 2, so Jacobi converges, with q one half.",
                  None, "~" + he("4T_1 & - T_2 & - T_3 & & = 140", "-T_1 & + 4T_2 & & - T_4 & = 160", "-T_1 & & + 4T_3 & - T_4 & = 40", "& - T_2 & - T_3 & + 4T_4 & = 60"), (r"4 > 1 + 1 \;\Rightarrow\; q = \tfrac12", LUC), td="A linear system", nghi=0.7)
        cu = [*self.xoa()]
        t = self.bang_so(["m", "T_1", "T_2", "T_3", "T_4", r"\Delta_m"], [[str(m), *(f"{v + 1e-9:.2f}" for v in X[m]), (f"{D[m - 1] + 1e-9:.2f}", LUC if m == 7 else MUC)] for m in (1, 2, 3, 4, 7)], (0.7, 1.25, 1.25, 1.25, 1.25, 1.2), x=-6.4, y=2.3, co=38, cao=0.75)
        self.canh("Start from zero, and take averages. ^After one step, only the edges have been felt. ^Then the heat spreads inside. ^The change halves every time. ^After 7 steps, it is below half a degree.",
                  [*cu, FadeIn(t[0])], [FadeIn(t[1]), *self.moi(o, X[1], mau)], [FadeIn(t[2]), *self.moi(o, X[2], mau)], [FadeIn(t[3]), FadeIn(t[4]), *self.moi(o, X[4], mau)], [FadeIn(t[5]), *self.moi(o, X[7], mau)], td="Iterate", nghi=0.8)
        self.bang(-6.3, 6.6, -2.0, 46, 0.25)
        self.canh("The exact values are 60, 65, 35 and 40. ^And since q is one half, the error is at most the last change.", [(r"\text{exact: } 60,\ 65,\ 35,\ 40", LUC), *self.moi(o, [60, 65, 35, 40], mau)], (r"\text{error} \le \Delta_m", XANH), nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("How many decimals does this deserve? ^Suppose the edges were measured to the nearest degree. Each edge value may be wrong by 0.5. ^Inside, we only take averages. An average is never more wrong than its worst part. ^So the inside is also uncertain by up to 0.5. ^There is no reason to iterate further than that. Report 60, not 59.609.",
                  None, r"|\Delta(\text{edge})| \le 0.5", None, (r"|\Delta T_k| \le 0.5", CAM), (rf"T_1 = {X[7][0]:.3f} \;\to\; T_1 \approx 60", LUC), td="Rounding: when is it enough?", nghi=0.9)
        self.nho([r"T = \text{average of four neighbours}", r"q = \tfrac12: \text{ error} \le \Delta_m", "#Stop when the method is as good as the data."],
                 "To recap. ^Balance means that every point is the average of its neighbours. ^With q one half, the last change bounds the error. ^And stop when the method is as good as your data.")
        self.luyen([r"\text{top } 60,\quad \text{other edges } 20"], "Find T₁, T₂, T₃ and T₄. Symmetry helps.", "Your turn. The top edge is at 60, and the other three are at 20. Find the four temperatures. Symmetry helps.")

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
