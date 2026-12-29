"""Khung hình chung cho mọi bài: nền vở ô ly, màu mực, giọng đọc, đường thẳng, ma trận."""
import os
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import *

from chung.giong_doc import doc

FONTS = Path(__file__).resolve().parent.parent / "assets/fonts"
# Giữ tham chiếu: nếu bị thu hồi, font sẽ tự gỡ đăng ký và chữ rơi về font khác
_phong = [register_font(str(f)) for f in FONTS.glob("*.ttf")]
for _f in _phong:
    _f.__enter__()

GIAY, KE, MUC, NHAT = "#FBFAF4", "#D9DEEF", "#1F2A55", "#6A7192"
XANH, DO, LUC, CAM, VANG, TIM = (
    "#1F5FD0", "#D0342C", "#13804A", "#A85B00", "#FFE08A", "#6B3FA0")
O = 0.45  # cạnh một ô vở

config.background_color = GIAY
MathTex.set_default(color=MUC)


CHU = os.environ.get("CHU", "en")  # ngôn ngữ của chữ trên hình: vi hoặc en


def tr(vi, en):
    return vi if CHU == "vi" else en


def hang(tex):
    """Ký hiệu hàng: H trong tiếng Việt, R trong tiếng Anh."""
    return tex.replace("H", tr("H", "R"))


def _gio(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def chu(s, co=32, mau=MUC, dam=False):
    t = Text(s, font="Be Vietnam Pro", weight=BOLD if dam else MEDIUM, font_size=96, color=mau)
    return t.scale(co / 96)


class BaiGiai(Scene):
    """Scene có nền vở ô ly và lời giảng đồng bộ với hình."""

    def setup(self):
        g = VGroup()
        for i in range(-16, 17):
            g.add(Line([i * O, -4, 0], [i * O, 4, 0]))
        for j in range(-9, 10):
            g.add(Line([-7.2, j * O, 0], [7.2, j * O, 0]))
        self.add(g.set_stroke(KE, 1.2).set_z_index(-10))

    @contextmanager
    def giang(self, en, vi=None, loi=None, nghi=0.6):
        """Đọc `loi` (mặc định là `en`); hình trong khối `with` chạy cùng lúc.

        `en` và `vi` là phụ đề hai thứ tiếng của câu đó.
        """
        wav, giay = doc(loi or en)
        self.add_sound(wav)
        dau = self.time
        self.__dict__.setdefault("phu_de", []).append((dau, dau + giay, en, vi))
        yield giay
        du = giay + nghi - (self.time - dau)
        if du < 0:
            print(f"Hình dài hơn lời {-du:.1f}s: {en[:50]}")
        self.wait(max(du, 0.1))

    def tear_down(self):
        ra = Path(config.media_dir) / "phu_de"
        ra.mkdir(parents=True, exist_ok=True)
        for k, ma in ((2, "en"), (3, "vi")):
            cau = [c for c in getattr(self, "phu_de", []) if c[k]]
            if cau:
                (ra / f"{type(self).__name__}.{ma}.srt").write_text("\n".join(
                    f"{n}\n{_gio(c[0])} --> {_gio(c[1])}\n{c[k]}\n" for n, c in enumerate(cau, 1)), encoding="utf-8")
        super().tear_down()

    def tieu_de(self, s):
        moi = chu(s, 38, dam=True).move_to([-6.3, 3.3, 0], aligned_edge=LEFT)
        if getattr(self, "td", None) is not None:
            self.remove(self.td)
        self.td = moi
        return FadeIn(moi, shift=UP * 0.2)


class MatPhang:
    """Hệ trục Oxy trùng với ô vở; một đơn vị bằng hai ô."""

    def __init__(self, goc=(1.8, -1.8), x=(-1, 5), y=(-1.5, 4.5)):
        self.goc, self.x, self.y, self.u = np.array([*goc, 0.0]), x, y, 2 * O
        self.truc = VGroup(
            Arrow(self.p(x[0], 0), self.p(x[1] + 0.2, 0), buff=0),
            Arrow(self.p(0, y[0]), self.p(0, y[1] + 0.2), buff=0),
        )
        for a in self.truc:
            a.set_stroke(MUC, 2.5).set_fill(MUC)
            a.tip.scale(0.55, about_point=a.tip.base)
        so = VGroup()
        for k in range(1, 5):
            so.add(MathTex(str(k), font_size=26, color=NHAT).next_to(self.p(k, 0), DOWN, 0.12))
            so.add(MathTex(str(k), font_size=26, color=NHAT).next_to(self.p(0, k), LEFT, 0.12))
        ten = VGroup(
            MathTex("x", font_size=34).next_to(self.p(x[1] + 0.2, 0), DOWN, 0.15),
            MathTex("y", font_size=34).next_to(self.p(0, y[1] + 0.2), LEFT, 0.15),
        )
        self.hinh = VGroup(self.truc, so, ten)

    def p(self, a, b):
        return self.goc + self.u * np.array([a, b, 0.0])

    def duong(self, a, b, c, mau):
        """Đoạn của đường thẳng ax + by = c nằm trong khung."""
        n = np.array([a, b], float)
        m = n * c / (n @ n)
        d = np.array([-b, a], float) / np.linalg.norm(n)
        lo, hi = -99.0, 99.0
        for mi, di, (l, h) in zip(m, d, (self.x, self.y)):
            if abs(di) > 1e-9:
                t = sorted(((l - mi) / di, (h - mi) / di))
                lo, hi = max(lo, t[0]), min(hi, t[1])
        return Line(self.p(*(m + lo * d)), self.p(*(m + hi * d)), color=mau, stroke_width=7)


class MaTran(VGroup):
    """Ma trận mở rộng, mỗi hàng một màu. `so` là danh sách các hàng, ghi bằng số hoặc LaTeX."""

    def __init__(self, so, tam, cot=1.15, hang=0.95, co=60, mau=(XANH, DO, CAM, TIM), vach=None):
        super().__init__()
        self.tam, self.cot, self.hang, self.co, self.mau = np.array(tam, float), cot, hang, co, mau
        self.m, self.n = len(so), len(so[0])
        self.o = [[self._so(v, i, j) for j, v in enumerate(h)] for i, h in enumerate(so)]
        w, h = self.n * cot / 2 + 0.13, self.m * hang / 2 + 0.03
        ngoac = VGroup(*[
            VMobject().set_points_as_corners(
                [self.tam + [s * (w - 0.22), h, 0], self.tam + [s * w, h, 0],
                 self.tam + [s * w, -h, 0], self.tam + [s * (w - 0.22), -h, 0]])
            for s in (-1, 1)
        ]).set_stroke(MUC, 4)
        k = self.n - 1 if vach is None else vach  # vạch đứng sau cột thứ k, 0 là không vẽ
        x = (k - self.n / 2) * cot
        vach = DashedLine(self.tam + [x, h - 0.08, 0], self.tam + [x, -h + 0.08, 0],
                          color=NHAT, stroke_width=2.5)
        self.ngoac = VGroup(ngoac, vach) if k else VGroup(ngoac)
        self.add(self.ngoac, *[x for h in self.o for x in h])

    def cho(self, i, j):
        return self.tam + [(j - (self.n - 1) / 2) * self.cot, ((self.m - 1) / 2 - i) * self.hang, 0]

    def _so(self, v, i, j):
        o = MathTex(str(v), font_size=self.co, color=self.mau[i])
        if o.width > 0.84 * self.cot:  # số dài thì thu nhỏ để không đè cột bên
            o.scale(0.84 * self.cot / o.width)
        return o.move_to(self.cho(i, j))

    def doi(self, i, j, v):
        """Animation thay số ở ô (i, j)."""
        cu, moi = self.o[i][j], self._so(v, i, j)
        self.remove(cu)
        self.o[i][j] = moi
        self.add(moi)
        return AnimationGroup(FadeOut(cu, shift=UP * 0.3), FadeIn(moi, shift=UP * 0.3))

    def tru(self, i, j):
        """Ô vàng đánh dấu phần tử trụ."""
        return RoundedRectangle(corner_radius=0.12, width=self.cot * 0.82, height=self.hang * 0.86,
                                stroke_width=0, fill_color=VANG, fill_opacity=1
                                ).move_to(self.cho(i, j)).set_z_index(-1)
