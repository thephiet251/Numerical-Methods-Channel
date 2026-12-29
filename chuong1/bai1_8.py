import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.8", ten="How deep does a floating ball sink?",
    bia=("How deep does", "a ball sink?", "Newton's method", r"h^3-3h^2+2.4=0"),
    mo_ta="A ball of radius 1 with 0.6 times the density of water floats. How deep does it sink? Build the equation, solve it with Newton's method, and then ask the honest question: how many digits of the answer make sense when the density is only known as 0.6?",
    luyen="The same ball has density 0.25 times that of water: h³ − 3h² + 1 = 0 on [0.6, 0.7]. Compute x₂ from the right end, and choose a sensible number of digits.",
    dap_an="f' < 0 and f'' = 6h − 6 < 0 on [0.6, 0.7], and f(0.7) = −0.127 < 0, so x₀ = 0.7. x₁ = 0.653480, x₂ = 0.652705 (exact 0.652704). A density known to two digits gives h ≈ 0.65.",
    the="floating ball, archimedes, newton's method, application, significant digits, error propagation")

f, df = lambda h: h**3 - 3 * h * h + 2.4, lambda h: 3 * h * h - 6 * h
X = [1.1]
for _ in range(3):
    X.append(X[-1] - f(X[-1]) / df(X[-1]))


class Bai1_8(Bai):
    def construct(self):
        self.mo("The floating ball", ["#Radius 1, density 0.6 times that of water.", r"\text{How deep does it sink?}"],
                "Drop a ball in water. It floats, partly under the surface. How deep does it sink? The answer hides in a cubic equation.")
        self.bang()
        c, r = np.array([3.9, -0.5, 0]), 1.9
        h = X[3]
        mn = c[1] - r + h * r
        nuoc = Rectangle(width=5.6, height=mn + 3.6, stroke_width=0, fill_color=XANH, fill_opacity=0.16).move_to([3.9, (mn - 3.6) / 2, 0]).set_z_index(-4)
        cau = Circle(r, color=CAM, stroke_width=6, fill_color=VANG, fill_opacity=0.55).move_to(c)
        mat = Line([1.1, mn, 0], [6.7, mn, 0], color=XANH, stroke_width=4)
        do = VGroup(DoubleArrow([6.2, c[1] - r, 0], [6.2, mn, 0], buff=0, color=DO, stroke_width=4, tip_length=0.18), DashedLine([3.9, c[1] - r, 0], [6.4, c[1] - r, 0], color=DO, stroke_width=2.5), MathTex("h", font_size=48, color=DO).move_to([6.55, (mn + c[1] - r) / 2, 0]))
        self.canh("Here is the ball, and h is the depth. ^By Archimedes, the water pushed away weighs as much as the ball. ^The part under water is a cap, with this volume. ^It must be 0.6 of the whole ball.",
                  [FadeIn(nuoc), FadeIn(cau), Create(mat), FadeIn(do)], None, r"V_{\text{cap}} = \frac{\pi h^2(3-h)}{3}", r"\frac{\pi h^2(3-h)}{3} = 0.6\cdot\frac{4\pi}{3}", td="Build the equation", nghi=0.7)
        self.canh("Cancel pi over 3, ^and move everything to one side. ^This is our equation.", r"3h^2 - h^3 = 2.4", (r"h^3 - 3h^2 + 2.4 = 0", XANH), nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Look for the root near one, since the ball is a bit more than half under water. ^At 1.1, f is positive, and at 1.2, it is negative. ^Here f goes down, and bends up. ^So f and f double prime have the same sign at 1.1. Start there.",
                  r"f(1.1) = 0.101,\quad f(1.2) = -0.192", r"f' = 3h^2 - 6h < 0,\quad f'' = 6h - 6 > 0", (r"x_0 = 1.1", LUC), td="Choose the start", nghi=0.7)
        self.canh("Newton's formula simplifies. ^One step gives 1.134007, ^the next, 1.134138, ^and the third is 1.1341378. ^The smallest slope is 2.88, so the error is below 2.6 × 10⁻⁹.",
                  r"~x_n = \frac{2x_{n-1}^3 - 3x_{n-1}^2 - 2.4}{3x_{n-1}^2 - 6x_{n-1}}", rf"x_1 = {X[1]:.6f}", rf"x_2 = {X[2]:.6f}", (rf"x_3 = {X[3]:.7f}", LUC), (r"|x_3 - \bar h| \le \frac{|f(x_3)|}{2.88} \le 2.6\times 10^{-9}", XANH), td="Compute", nghi=0.8)
        assert abs(f(X[3])) / 2.88 <= 2.6e-9 and abs((2 * 1.1**3 - 3 * 1.21 - 2.4) / df(1.1) - X[1]) < 1e-12

        self.het_hinh()
        self.bang_rong()
        lo = lambda d: min((z.real for z in np.roots([1, -3, 0, 4 * d]) if abs(z.imag) < 1e-9 and 0 < z.real < 2), key=lambda z: abs(z - 1.13))
        a, b = lo(.595), lo(.605)
        self.canh("Eight correct decimals. But do they mean anything? ^The density was given as 0.6. If that is a rounded number, say between 0.595 and 0.605, ^then the depth can be anything from this ^to this.",
                  None, r"0.595 \le \text{density} \le 0.605", rf"h(0.595) \approx {a:.4f}", rf"h(0.605) \approx {b:.4f}", td="Rounding: how many digits make sense?", nghi=0.7)
        self.canh(f"The data allow an error of about 0.007. ^So the honest answer is about 1.13, and even its last digit is uncertain. ^The method was perfect. The data were not. Never report more digits than your data can support.",
                  None, (r"h \approx 1.13", LUC), None, nghi=1)
        print("mat do", a, b)
        self.nho([r"\text{Physics} \to f(h) = 0", r"\text{Start where } f\cdot f'' > 0", "#Do not report more digits than the data support."],
                 "To recap. ^Turn the physics into an equation. ^Start Newton at the right end. ^And do not report more digits than your data can support.")
        self.luyen([r"h^3 - 3h^2 + 1 = 0 \quad\text{on } [0.6,\,0.7]"], "Density 0.25: compute x₂ and choose the number of digits.", "Your turn. This is the same ball with density 0.25. Compute x₂, and choose a sensible number of digits.")
