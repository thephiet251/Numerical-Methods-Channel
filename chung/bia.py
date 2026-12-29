"""Ảnh bìa: hai dòng tên lớn, một dòng đỏ, công thức bên phải hoặc bên dưới."""
from chung.khung import *


class Bia(BaiGiai):
    def __init__(self, tt, **kw):
        self.tt = tt
        super().__init__(**kw)

    def construct(self):
        a, b, moi, tex = self.tt["bia"]
        t = VGroup(chu(a, 84, dam=True), chu(b, 84, dam=True), chu(moi, 52, DO, dam=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        f = MathTex(tex, font_size=110, color=XANH)
        if t.width > 12.6:
            t.scale(12.6 / t.width)
        if f.width / f.height < 2 and t.width < 7.6:  # công thức vuông: đặt bên phải
            f.scale(min(4.6 / f.width, 5.6 / f.height, 1.6))
            t.move_to([-6.3, 0, 0], aligned_edge=LEFT)
            f.move_to([(t.get_right()[0] + 6.9) / 2, 0, 0])
        else:
            f.scale(min(12.2 / f.width, 2.3 / f.height, 1.5))
            VGroup(t, f).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to([-6.3, 0, 0], aligned_edge=LEFT)
        self.add(t, f)
