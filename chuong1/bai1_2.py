import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.2", ten="How good is an approximate root?",
    bia=("How good is", "my root?", "bound the error", r"|x^*-\bar x|\le\frac{|f(x^*)|}{m}"),
    mo_ta="You have an approximate root. How far is it from the true one? One formula answers that for every method. See where it comes from, use it on 5x³ + 12x − 5 = 0 and x³ − 5x² + 12 = 0, and round the answer in the safe direction.",
    luyen="x³ + x − 1 = 0 has a root in [0.5, 1]. Bound the error of x* = 0.68.",
    dap_an="f' = 3x² + 1 is increasing, so m = f'(0.5) = 1.75. |f(0.68)| = 0.005568, and 0.005568/1.75 = 0.00318…, so the error is at most 0.0032 (rounded up).",
    the="error bound, approximate root, mean value theorem, general error estimate, rounding up")

f = lambda x: 5 * x**3 + 12 * x - 5


class Bai1_2(Bai):
    def construct(self):
        self.mo("How good is this root?", [r"5x^3 + 12x - 5 = 0 \quad\text{on } [0,1]", r"x^* = 0.40"],
                "Someone tells you that the root is about 0.40. You do not know the true root. Can you still say how far off it is?")
        D = DoThi((0.18, 0.66), (-3, 4.6), so=(), khung=(0.9, 6.3, -3.2, 2.5))
        r = min(np.roots([5, 0, 12, -5]), key=lambda z: abs(z.imag)).real
        self.canh("Zoom in on the root. ^Our point is 0.40, here drawn a little further away. ^Go up to the curve. That height is f. ^The height, divided by the slope, tells us the horizontal distance.",
                  [FadeIn(D.hinh), Create(D.cong(f)), FadeIn(D.diem(r, 0, LUC)), FadeIn(D.nhan(r"\bar x", r, 0, DR, LUC))],
                  [FadeIn(D.diem(0.58, 0)), FadeIn(D.nhan("x^*", 0.58, 0, DOWN, DO))],
                  [FadeIn(D.giong(0.58, f(0.58), DO)), FadeIn(D.diem(0.58, f(0.58))), FadeIn(D.nhan("f(x^*)", 0.58, f(0.58) / 2, RIGHT, DO))],
                  [Create(Line(D.p(r, 0), D.p(0.58, 0), color=CAM, stroke_width=9)), r"\text{distance} = \frac{\text{height}}{\text{slope}}"], td="Height over slope", nghi=0.8)
        self.canh("The slope changes along the curve, ^so take the smallest slope on the interval, and call it m. ^The smallest slope gives the largest distance. ^That is our bound. It works for any approximate root, from any method.",
                  None, r"m = \min_{[a,b]} |f'(x)|", None, (r"|x^* - \bar x| \le \frac{|f(x^*)|}{m}", XANH), nghi=0.9)
        self.het_hinh()
        self.bang_rong()
        self.canh("Now use it. ^The derivative is smallest at zero, so m is 12. ^Put 0.40 into f: we get 0.12. ^Divide. ^The error is at most 0.01.",
                  r"f'(x) = 15x^2 + 12 \;\Rightarrow\; m = f'(0) = 12", r"f(0.40) = 0.32 + 4.8 - 5 = 0.12", r"\frac{0.12}{12}", (r"|x^* - \bar x| \le 0.01", LUC), td="Compute", nghi=0.8)
        self.canh(f"So the true root is between 0.39 and 0.41. ^In fact it is {r:.4f}, so the promise holds.",
                  (rf"\bar x = {r:.4f}\ldots \in [0.39,\,0.41]", LUC), nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("A second one, where rounding matters. ^The approximate root is −1.37, in the interval from −2 to −1. ^The smallest slope is 13, at −1. ^And f is 0.044147. ^The calculator says 0.0033959.",
                  r"x^3 - 5x^2 + 12 = 0,\quad x^* = -1.37 \in [-2,-1]", r"|f'(-1)| = 13,\;\; |f'(-2)| = 32 \;\Rightarrow\; m = 13", r"f(-1.37) = 0.044147", r"\frac{0.044147}{13} = 0.0033959\ldots", td="Which way do we round?", nghi=0.8)
        self.canh("Suppose you want three decimals. ^Ordinary rounding gives 0.003. ^But that is less than the bound, so it promises too much. ^Round up: 0.004. ^With four decimals, it is 0.0034.",
                  r"~\frac{|f(x^*)|}{m} = 0.0033959\ldots", (r"0.003 \quad\times", DO), None, (r"|x^* - \bar x| \le 0.004", LUC), (r"|x^* - \bar x| \le 0.0034", LUC), nghi=0.8)
        self.canh("If m itself is not a nice number, ^round it down. ^A smaller m gives a bigger bound, and that is the safe side.",
                  None, r"~m = 1.21753\ldots \;\to\; 1.217", (r"\text{smaller } m \Rightarrow \text{larger, safer bound}", XANH), td="Rounding m", nghi=0.8)
        self.nho([r"|x^* - \bar x| \le \frac{|f(x^*)|}{m}", r"m = \min |f'| \text{ : round it down}", "#Round the final bound up."],
                 "To recap. ^Height over the smallest slope. ^Round m down. ^And round the bound up.")
        self.luyen([r"x^3 + x - 1 = 0 \text{ on } [0.5,1]", r"x^* = 0.68"], "Bound the error of x*. Which way do you round?", "Your turn. Bound the error of 0.68, and round it the right way.")
