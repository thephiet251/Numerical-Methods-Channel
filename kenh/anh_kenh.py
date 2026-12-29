"""Ảnh đại diện và ảnh bìa kênh YouTube.

manim -s -r 800,800 kenh/anh_kenh.py AnhDaiDien
manim -s -r 2560,1440 kenh/anh_kenh.py AnhBiaKenh
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *


def tiep_tuyen(o=1.0, net=14):
    """Hai bước Newton: đường cong xanh, tiếp tuyến đỏ và cam đi về nghiệm."""
    f, df = lambda x: 0.32 * x * x - 0.45, lambda x: 0.64 * x
    p = lambda x, y: np.array([(x - 1.75) * o, (y - 0.95) * o, 0])
    g = VGroup(Line(p(0.1, 0), p(3.4, 0)).set_stroke(MUC, net * 0.7),
               VMobject().set_points_smoothly([p(x, f(x)) for x in np.linspace(0.35, 3.12, 20)]).set_stroke(XANH, net))
    x = 2.95
    for m in (DO, CAM):
        x1 = x - f(x) / df(x)
        g.add(DashedLine(p(x, 0), p(x, f(x)), dash_length=0.09 * o).set_stroke(NHAT, net * 0.4),
              Line(p(x, f(x)), p(x1, 0)).set_stroke(m, net * 0.8), Dot(p(x, f(x)), radius=0.1 * o, color=m))
        x = x1
    return g.add(Dot(p(x, 0), radius=0.12 * o, color=LUC)).move_to(ORIGIN)


class AnhDaiDien(Scene):
    def construct(self):
        self.camera.background_color = GIAY
        # YouTube cắt thành hình tròn nên chừa mép
        self.add(tiep_tuyen(2.65, 44))


class AnhBiaKenh(Scene):
    def construct(self):
        self.camera.background_color = GIAY
        for i in range(-20, 21):
            self.add(Line([i * O, -4.2, 0], [i * O, 4.2, 0]).set_stroke(KE, 1.5))
        for j in range(-10, 11):
            self.add(Line([-7.4, j * O, 0], [7.4, j * O, 0]).set_stroke(KE, 1.5))
        # vùng luôn hiện trên mọi thiết bị: 1546x423 giữa ảnh, tức 8.6 x 2.35 đơn vị
        t = VGroup(chu("Numerical Methods,", 50, dam=True), chu("Step by Step", 50, DO, dam=True),
                   chu("Every step, solved and animated", 23, NHAT)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        g = VGroup(tiep_tuyen(0.78, 7), t).arrange(RIGHT, buff=0.5)
        if g.width > 8.2:
            g.scale(8.2 / g.width)
        self.add(g.move_to(ORIGIN))
