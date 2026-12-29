"""Khung viết bài gọn: mỗi cảnh là một câu lời giảng kèm các bước hình.

Trong lời giảng:
  ^               mốc: bước hình tiếp theo chạy khi giọng đọc tới đây
  {hiện|đọc}      phụ đề ghi "hiện", giọng đọc nói "đọc"

Mỗi bước hình là một trong các kiểu:
  "tex"           viết thêm một dòng LaTeX vào bảng bên trái
  ("tex", màu)    như trên, có màu
  "#chữ"          viết một dòng chữ thường
  "~..."          xoá bảng rồi mới viết
  Animation       chạy animation; danh sách [..] chạy các mục cùng lúc
  hàm             gọi hàm (hàm trả về Animation thì chạy nó)
"""
import re

from chung.khung import *
from chung.loi_doc import noi as _noi

_DOAN = re.compile(r"\{([^{}|]*)\|([^{}]*)\}")


def _doc(s):
    return _noi(_DOAN.sub(r"\2", s))


def _hien(s):
    return _DOAN.sub(r"\1", s)


def mt(s, vach=None):
    """mt("1 2; 3 4") là LaTeX của ma trận; mt("1 2 5; 3 4 6", 2) có vạch sau cột 2."""
    h = [r.split() for r in s.split(";")]
    n = len(h[0])
    cot = "r" * n if not vach else "r" * vach + "|" + "r" * (n - vach)
    return r"\left[\begin{array}{%s}%s\end{array}\right]" % (cot, r"\\".join("&".join(r) for r in h))


def cot(*v):
    return r"\begin{bmatrix}%s\end{bmatrix}" % r"\\".join(map(str, v))


class Bai(BaiGiai):
    """Lớp cha của các bài từ chương 1 đến chương 6."""

    chup = None
    doc = staticmethod(doc)

    def setup(self):
        super().setup()
        self.moc, self.dong, self._mo, self.td = [], [], None, None
        self.bang()

    # ----- Bảng viết bên trái -----
    def bang(self, x=-6.3, rong=6.3, y=2.45, co=50, buff=0.3):
        self._b = (x, rong, y, co, buff)

    def bang_rong(self, y=2.2, co=60, buff=0.36):
        """Bảng chữ to, dùng cả chiều ngang khi cảnh không có hình."""
        self.bang(-6.3, 12.4, y, co, buff)

    def _dong(self, s):
        mau = MUC
        if isinstance(s, tuple):
            s, mau = s
        x, rong, y, co, buff = self._b
        m = chu(s[1:], co * 0.66, mau) if s.startswith("#") else MathTex(s, font_size=co, color=mau)
        if m.width > rong:
            m.scale(rong / m.width)
        tren = self.dong[-1].get_bottom()[1] - buff if self.dong else y
        m.move_to([x, tren, 0], aligned_edge=UL)
        if m.get_bottom()[1] < -3.85:
            print(f"!! {type(self).__name__}: tràn đáy bảng: {s[:50]}")
        self.dong.append(m)
        return m

    def ghi(self, s):
        """Animation viết một dòng vào bảng."""
        ma = s[0] if isinstance(s, tuple) else s
        anim = []
        if ma.startswith("~"):
            anim, self.dong = [FadeOut(d) for d in self.dong], []
            s = (ma[1:], s[1]) if isinstance(s, tuple) else ma[1:]
        m = self._dong(s)
        return AnimationGroup(*anim, FadeIn(m, shift=UP * 0.15))

    def xoa(self):
        cu, self.dong = self.dong, []
        return [FadeOut(d) for d in cu]

    # ----- Một cảnh -----
    def _buoc(self, b):
        if callable(b) and not isinstance(b, (Animation, Mobject)) and not hasattr(b, "build"):
            b = b()
        if b is None:
            return []
        if isinstance(b, (str, tuple)):
            return [self.ghi(b)]
        if isinstance(b, (list, VGroup)) and not isinstance(b, Mobject):
            return [a for x in b for a in self._buoc(x)]
        if isinstance(b, Mobject):
            return [FadeIn(b)]
        return [b]

    def canh(self, loi, *buoc, td=None, nghi=0.45, lau=0.9):
        """Đọc `loi`; bước thứ k chạy ở mốc ^ thứ k."""
        noi = _doc(loi)
        doan = noi.split("^")
        sach = "".join(doan)
        wav, giay = self.doc(re.sub(r"\s+", " ", sach).strip())
        dau, tong, vt, moc = self.time, max(len(sach), 1), 0, []
        for d in doan[:-1]:
            vt += len(d)
            moc.append(dau + giay * vt / tong)
        if len(buoc) == len(moc) + 1:  # bước đầu chạy ngay khi câu bắt đầu
            moc.insert(0, dau)
        if len(moc) != len(buoc):
            raise ValueError(f"{len(moc)} mốc nhưng {len(buoc)} bước: {loi[:60]}")
        if wav:
            self.add_sound(wav)
        self._phu_de(loi.replace("^", ""), dau, giay)
        vao = []
        if self._mo is not None:
            vao += [FadeOut(self._mo)]
            self._mo = None
        if td is not None:
            self.moc.append((dau, td))
            vao.append(self.tieu_de(td))
        if vao:
            self.play(*vao, run_time=0.5)
        for k, b in enumerate(buoc):
            if moc[k] - self.time > 0.07:
                self.wait(moc[k] - self.time)
            het = moc[k + 1] if k + 1 < len(moc) else dau + giay + nghi
            anim = self._buoc(b)
            if anim:
                self.play(*anim, run_time=min(lau, max(0.4, het - self.time - 0.05)))
        du = dau + giay + nghi - self.time
        if du < -0.8:
            print(f"!! {type(self).__name__}: hình dài hơn lời {-du:.1f}s: {loi[:50]}")
        self.wait(max(du, 0.07))
        if getattr(self, "chup", None) is not None:  # bản nháp: chụp khung cuối cảnh
            self.renderer.update_frame(self, ignore_skipping=True)
            self.chup.append(self.renderer.camera.get_image().convert("RGB"))

    def _phu_de(self, loi, dau, giay):
        """Chia phụ đề theo câu, thời gian tỉ lệ với độ dài lời đọc."""
        cau = [c for c in re.split(r"(?<=[.?!])\s+", loi.strip()) if c]
        dai = [len(_doc(c)) for c in cau]
        for c, n in zip(cau, dai):
            t = giay * n / sum(dai)
            self.__dict__.setdefault("phu_de", []).append((dau, dau + t - 0.03, re.sub(r"\s+", " ", _hien(c)), None))
            dau += t

    # ----- Bảng số -----
    def bang_so(self, dau, hang, cot, x=-6.2, y=2.35, co=42, cao=0.62):
        """Bảng có dòng đầu và các hàng; trả về danh sách nhóm [đầu, hàng 1, ...] để hiện dần.

        Ô là LaTeX, hoặc (LaTeX, màu); `cot` là bề rộng từng cột.
        """
        moc = x + np.cumsum([0, *cot])
        nhom = []
        for i, h in enumerate([dau, *hang]):
            g = VGroup()
            for j, o in enumerate(h):
                o, mau = o if isinstance(o, tuple) else (o, NHAT if i == 0 else MUC)
                if o == "":
                    continue
                m = MathTex(o, font_size=co, color=mau)
                if m.width > cot[j] * 0.9:
                    m.scale(cot[j] * 0.9 / m.width)
                if m.height > cao * 0.92:
                    m.scale(cao * 0.92 / m.height)
                g.add(m.move_to([(moc[j] + moc[j + 1]) / 2, y - i * cao, 0]))
            if i == 0:
                g.add(Line([moc[0], y - cao / 2, 0], [moc[-1], y - cao / 2, 0], color=NHAT, stroke_width=2.5))
            nhom.append(g)
        if y - len(hang) * cao < -3.75:
            print(f"!! {type(self).__name__}: bảng số tràn đáy")
        if moc[-1] > 7:
            print(f"!! {type(self).__name__}: bảng số tràn phải")
        return nhom

    # ----- Mở bài, ghi nhớ, tự luyện -----
    def mo(self, ten, de, loi, co=72):
        """Đề bài ở giữa màn hình; tự biến mất khi sang cảnh sau."""
        t = chu(ten, 50, dam=True)
        d = VGroup(*[MathTex(x, font_size=co) if not x.startswith("#") else chu(x[1:], 34, NHAT) for x in de]
                   ).arrange(DOWN, buff=0.4)
        g = VGroup(t, d).arrange(DOWN, buff=0.75)
        for m in (t, d):
            if m.width > 12.6:
                m.scale(12.6 / m.width)
        self.moc.append((0, "The problem"))
        self.canh("^" + loi, [FadeIn(t, shift=UP * 0.2), FadeIn(d)])
        self._mo = g

    def het_hinh(self):
        """Xoá mọi thứ trừ nền vở."""
        ra = [m for m in self.mobjects if m.z_index > -10]
        self.dong, self._mo, self.td = [], None, None
        if ra:
            self.play(*[FadeOut(m) for m in ra], run_time=0.5)

    def nho(self, dong, loi, td="Remember"):
        """Các ý cần nhớ, mỗi ý hiện ở một mốc ^."""
        self.het_hinh()
        g = VGroup(*[VGroup(chu(str(k), 52, (XANH, DO, CAM, TIM)[k - 1], dam=True),
                            chu(s[1:], 36) if s.startswith("#") else MathTex(s, font_size=56)
                            ).arrange(RIGHT, buff=0.45) for k, s in enumerate(dong, 1)]
                   ).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        if g.width > 12.4:
            g.scale(12.4 / g.width)
        if g.height > 5.6:  # bốn ý có phân số thì cao, không để chạm tiêu đề
            g.scale(5.6 / g.height)
        g.move_to([-6.1, min(0.2, 2.45 - g.height / 2), 0], aligned_edge=LEFT)
        self.canh(loi, *[FadeIn(x, shift=RIGHT * 0.3) for x in g], td=td)

    def luyen(self, de, hoi, loi, co=72):
        self.het_hinh()
        self.moc.append((self.time, "Your turn"))
        g = VGroup(chu("Your turn", 58, dam=True), *[MathTex(x, font_size=co) for x in de], chu(hoi, 34, NHAT)
                   ).arrange(DOWN, buff=0.55)
        if g.width > 12.6:
            g.scale(12.6 / g.width)
        self.canh("^" + loi, FadeIn(g, shift=UP * 0.2), nghi=2.5)

    # ----- Ma trận động -----
    def khu(self, m, i, phep, moi):
        """Bước hình: áp phép biến đổi lên hàng i (từ 0), ghi phép đó bên phải ma trận."""
        def chay():
            nhan = MathTex(phep, font_size=38, color=m.mau[i]).move_to(
                [m.ngoac.get_right()[0] + 0.25, m.cho(i, 0)[1], 0], aligned_edge=LEFT)
            cu = getattr(m, "nhan", None)
            m.nhan = nhan
            return ([FadeOut(cu)] if cu else []) + [FadeIn(nhan)] + [
                m.doi(i, j, v) for j, v in enumerate(moi.split()) if m.o[i][j].get_tex_string() != v]
        return chay

    def ra_hinh(self, *ms):
        return [FadeOut(m) for m in ms]


class Phang(MatPhang):
    """Mặt phẳng toạ độ có véctơ, lưới và phép biến đổi tuyến tính."""

    def __init__(self, goc=(3.4, -0.6), u=0.9, x=(-3, 3), y=(-3, 3), so=False, ten=("x", "y")):
        self.goc, self.x, self.y, self.u = np.array([*goc, 0.0]), x, y, u
        self.truc = VGroup(Arrow(self.p(x[0], 0), self.p(x[1], 0) + RIGHT * 0.25, buff=0),
                           Arrow(self.p(0, y[0]), self.p(0, y[1]) + UP * 0.25, buff=0))
        for a in self.truc:
            a.set_stroke(NHAT, 2).set_fill(NHAT)
            a.tip.set_color(NHAT).scale(0.5, about_point=a.tip.base)
        n = VGroup(MathTex(ten[0], font_size=30, color=NHAT).next_to(self.truc[0], RIGHT, 0.1),
                   MathTex(ten[1], font_size=30, color=NHAT).next_to(self.truc[1], UP, 0.08))
        self.hinh = VGroup(self.truc, n)
        if so:
            for k in range(int(np.ceil(x[0])), int(x[1]) + 1):
                if k:
                    self.hinh.add(MathTex(str(k), font_size=22, color=NHAT).next_to(self.p(k, 0), DOWN, 0.1))
            for k in range(int(np.ceil(y[0])), int(y[1]) + 1):
                if k:
                    self.hinh.add(MathTex(str(k), font_size=22, color=NHAT).next_to(self.p(0, k), LEFT, 0.1))

    def vec(self, a, b, mau=XANH, ten=None, huong=None, tu=(0, 0), day=6):
        d = np.array([a, b], float) * self.u
        dai = np.linalg.norm(d)
        v = Arrow(self.p(*tu), self.p(tu[0] + a, tu[1] + b), buff=0, color=mau, stroke_width=day,
                  tip_length=min(0.24, dai * 0.4), max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=1)
        g = VGroup(v)
        if ten:
            h = np.array([*(d / max(dai, 1e-9)), 0]) if huong is None else np.array(huong, float)
            g.add(MathTex(ten, font_size=36, color=mau).set_background_stroke(color=GIAY, width=7)
                  .move_to(self.p(tu[0] + a, tu[1] + b) + 0.36 * h))
        return g

    def diem(self, a, b, mau=LUC, ten=None, huong=UR, r=0.09):
        g = VGroup(Dot(self.p(a, b), radius=r, color=mau).set_z_index(4))
        if ten:
            g.add(MathTex(ten, font_size=34, color=mau).set_background_stroke(color=GIAY, width=7)
                  .next_to(self.p(a, b), huong, 0.12))
        return g

    def luoi(self, M=((1, 0), (0, 1)), n=3, mau=XANH, dam=0.35, day=2):
        """Lưới n ô mỗi phía, đã qua phép biến đổi M."""
        M = np.array(M, float)
        g = VGroup()
        for k in range(-n, n + 1):
            for a, b in (((k, -n), (k, n)), ((-n, k), (n, k))):
                g.add(Line(self.p(*(M @ a)), self.p(*(M @ b))))
        return g.set_stroke(mau, day, dam).set_z_index(-5)

    def hinh_binh_hanh(self, a, b, mau=VANG, dam=0.6):
        return Polygon(self.p(0, 0), self.p(*a), self.p(a[0] + b[0], a[1] + b[1]), self.p(*b),
                       stroke_width=0, fill_color=mau, fill_opacity=dam).set_z_index(-4)

    def thang(self, a, b, mau=NHAT, day=3):
        """Đường thẳng qua gốc theo hướng (a, b)."""
        k = min((self.x[1] / abs(a)) if a else 99, (self.y[1] / abs(b)) if b else 99)
        return Line(self.p(-k * a, -k * b), self.p(k * a, k * b), color=mau, stroke_width=day).set_z_index(-2)

    def cung(self, t1, t2, r=0.7, mau=CAM, ten=None):
        g = VGroup(Arc(r, t1, t2 - t1, arc_center=self.p(0, 0), color=mau, stroke_width=4))
        if ten:
            t = (t1 + t2) / 2
            g.add(MathTex(ten, font_size=32, color=mau).move_to(self.p(0, 0) + (r + 0.38) * np.array([np.cos(t), np.sin(t), 0])))
        return g


class KhongGian:
    """Hình chiếu của R^3: x ra trước, y sang phải, z lên trên."""

    def __init__(self, goc=(3.4, -0.7), u=0.9, truc=2.4):
        self.goc, self.u = np.array([*goc, 0.0]), u
        self.hinh = VGroup()
        for v, t in (((truc * 1.15, 0, 0), "x_1"), ((0, truc, 0), "x_2"), ((0, 0, truc), "x_3")):
            a = Arrow(self.p(0, 0, 0), self.p(*v), buff=0).set_stroke(NHAT, 2).set_fill(NHAT)
            a.tip.set_color(NHAT).scale(0.5, about_point=a.tip.base)
            d = self.p(*v) - self.goc
            self.hinh.add(a, MathTex(t, font_size=28, color=NHAT).move_to(self.p(*v) + 0.25 * d / np.linalg.norm(d)))

    def p(self, x, y, z):
        return self.goc + self.u * np.array([-0.55 * x + 0.98 * y, -0.42 * x - 0.14 * y + z, 0.0])

    def vec(self, v, mau=XANH, ten=None, tu=(0, 0, 0), huong=None, day=6):
        a, b = self.p(*tu), self.p(*(np.array(tu) + v))
        d = b - a
        dai = np.linalg.norm(d)
        g = VGroup(Arrow(a, b, buff=0, color=mau, stroke_width=day, tip_length=min(0.24, dai * 0.4),
                         max_stroke_width_to_length_ratio=99, max_tip_length_to_length_ratio=1))
        if ten:
            h = d / max(dai, 1e-9) if huong is None else np.array(huong, float)
            g.add(MathTex(ten, font_size=36, color=mau).set_background_stroke(color=GIAY, width=7).move_to(b + 0.36 * h))
        return g

    def mat(self, a, b, r=1.0, mau=XANH, dam=0.18):
        """Mảnh của mặt phẳng sinh bởi hai véctơ a, b."""
        a, b = np.array(a, float), np.array(b, float)
        a = a / np.linalg.norm(a)
        b = b - (b @ a) * a
        b = b / np.linalg.norm(b)
        q = [r * (s * a + t * b) * 1.9 for s, t in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
        return Polygon(*[self.p(*x) for x in q], stroke_color=mau, stroke_width=2, fill_color=mau,
                       fill_opacity=dam).set_z_index(-4)

    def net(self, a, b, mau=NHAT):
        return DashedLine(self.p(*a), self.p(*b), color=mau, stroke_width=4)


def tam_che(x=0.35):
    """Tấm giấy che nửa trái để lưới biến đổi không tràn sang phần chữ."""
    g = VGroup(Rectangle(width=x + 7.3, height=8.2, stroke_width=0, fill_color=GIAY, fill_opacity=1)
               .move_to([(x - 7.3) / 2, 0, 0]))
    for i in range(-16, int(np.floor(x / O)) + 1):
        g.add(Line([i * O, -4, 0], [i * O, 4, 0]).set_stroke(KE, 1.2))
    for j in range(-9, 10):
        g.add(Line([-7.2, j * O, 0], [x, j * O, 0]).set_stroke(KE, 1.2))
    return g.set_z_index(-3)


def he(*hang):
    """Hệ phương trình canh cột: he("10x_1 & -x_2 & =6", ...)."""
    n = max(h.count("&") for h in hang) + 1
    hang = [re.sub(r"&\s*([-+=])\s*", r"& {}\1{} ", h) for h in hang]
    hang = [re.sub(r"\{\}=\{\} (.+)$", r"{}={}{\1}", h) for h in hang]
    return r"\left\{\begin{array}{%s}%s\end{array}\right." % ("r@{\\,}" * (n - 1) + "l", r"\\".join(hang))
