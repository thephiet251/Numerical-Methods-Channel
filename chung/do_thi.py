"""Đồ thị hàm số cho các bài phương pháp tính: hai trục có tỉ lệ riêng, tiếp tuyến, điểm, đường gióng."""
from chung.khung import *


class DoThi:
    """Vẽ y = f(x) trong khung màn hình `khung` = (trái, phải, dưới, trên)."""

    def __init__(self, x, y, khung=(0.9, 6.5, -3.2, 2.5), so=(), nhan_x="x"):
        self.x, self.y, self.khung = x, y, khung
        a, b, c, d = khung
        self.ux, self.uy = (b - a) / (x[1] - x[0]), (d - c) / (y[1] - y[0])
        y0 = min(max(0, y[0]), y[1])
        truc = Arrow([a - 0.15, self.p(0, y0)[1], 0], [b + 0.35, self.p(0, y0)[1], 0], buff=0).set_stroke(NHAT, 2.5).set_fill(NHAT)
        truc.tip.set_color(NHAT).scale(0.5, about_point=truc.tip.base)
        self.hinh = VGroup(truc, MathTex(nhan_x, font_size=32, color=NHAT).next_to(truc, RIGHT, 0.08))
        for s in so:
            self.hinh.add(Line(self.p(s, y0) + DOWN * 0.07, self.p(s, y0) + UP * 0.07, color=NHAT, stroke_width=2.5),
                          self.nhan(f"{s:g}", s, y0, DOWN, NHAT, 28))

    def p(self, x, y):
        a, _, c, _ = self.khung
        return np.array([a + (x - self.x[0]) * self.ux, c + (y - self.y[0]) * self.uy, 0.0])

    def cong(self, f, mau=XANH, x=None, day=6):
        """Đồ thị của f, cắt gọn trong khung."""
        t = np.linspace(*(x or self.x), 400)
        q = [self.p(s, f(s)) for s in t if self.y[0] <= f(s) <= self.y[1]]
        return VMobject().set_points_smoothly(q[::4] + [q[-1]]).set_stroke(mau, day)

    def tiep_tuyen(self, f, df, x0, mau=DO, day=4, du=0.0):
        """Tiếp tuyến tại x0, kéo tới chỗ cắt trục hoành và dư ra một chút."""
        x1 = x0 - f(x0) / df(x0)
        k, len_ = du * (self.x[1] - self.x[0]), 0.035 * (self.x[1] - self.x[0])
        s = 1 if x0 > x1 else -1
        dt = lambda t: f(x0) + df(x0) * (t - x0)
        return Line(self.p(x0 + s * len_, dt(x0 + s * len_)), self.p(x1 - s * k, dt(x1 - s * k)), color=mau, stroke_width=day)

    def diem(self, x, y, mau=DO, r=0.085):
        return Dot(self.p(x, y), radius=r, color=mau).set_z_index(4)

    def giong(self, x, y, mau=NHAT):
        return DashedLine(self.p(x, 0), self.p(x, y), color=mau, stroke_width=3)

    def nhan(self, tex, x, y, huong=DOWN, mau=MUC, co=36, buff=0.14):
        return MathTex(tex, font_size=co, color=mau).set_background_stroke(color=GIAY, width=7).next_to(self.p(x, y), huong, buff)

    def doan(self, a, b, mau=CAM, day=4):
        return Line(self.p(*a), self.p(*b), color=mau, stroke_width=day)

    def mang_nhen(self, g, x0, n, mau=CAM, day=4):
        """Đường mạng nhện của phép lặp x = g(x), bắt đầu từ trục hoành."""
        v, y = VGroup(), 0
        for _ in range(n):
            v.add(self.doan((x0, y), (x0, g(x0)), mau, day), self.doan((x0, g(x0)), (g(x0), g(x0)), mau, day))
            x0 = y = g(x0)
        return v

    def to(self, f, a, b, mau=XANH, dam=0.22, n=60):
        """Miền dưới đồ thị f trên [a, b]."""
        t = np.linspace(a, b, n)
        return Polygon(self.p(a, 0), *[self.p(s, f(s)) for s in t], self.p(b, 0), stroke_width=0, fill_color=mau, fill_opacity=dam).set_z_index(-3)

    def gap_khuc(self, cac_diem, mau=DO, day=5, cham=True):
        """Đường gấp khúc nối các điểm (x, y), có chấm ở từng điểm."""
        g = VGroup(VMobject().set_points_as_corners([self.p(*q) for q in cac_diem]).set_stroke(mau, day))
        if cham:
            g.add(*[self.diem(*q, mau, 0.07) for q in cac_diem])
        return g
