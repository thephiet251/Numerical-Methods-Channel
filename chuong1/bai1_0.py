import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.0", ten="Rounding errors: which digits can you trust?",
    bia=("Rounding", "errors", "which digits count?", r"\sqrt{1001}-\sqrt{1000}"),
    mo_ta="Every number in numerical methods is rounded somewhere. Learn four rules that the whole course uses: how big a rounding error can be, why error bounds are rounded up, what happens when you round f and m before putting them into the error formula |f|/m (the bound becomes false, or almost twice too big), and why subtracting nearly equal numbers destroys accuracy.",
    luyen="Compute √2501 − 50 with five significant digits, first directly, then without the subtraction.",
    dap_an="√2501 ≈ 50.010, so the direct subtraction gives 0.010 (two digits at best). Rewritten: 1/(√2501 + 50) = 1/100.01 ≈ 0.0099990, and all five digits are correct.",
    the="rounding error, significant digits, absolute error, loss of significance, cancellation, error bound")


# Ví dụ làm tròn giữa chừng: ln x = 1.4 trên [4, 4.1], x* = 4.1
F, M = math.log(4.1) - 1.4, 1 / 4.1
SAI = 4.1 - math.exp(1.4)
assert f"{F:.6f}" == "0.010987" and f"{M:.6f}" == "0.243902" and f"{F / M:.6f}" == "0.045047"
assert f"{0.01 / 0.24:.6f}" == "0.041667" and f"{0.02 / 0.24:.6f}" == "0.083333" and f"{SAI:.6f}" == "0.044800"
assert f"{0.01099 / 0.2439:.5f}" == "0.04506" and round(0.02 / 0.24 / (F / M), 2) == 1.85
assert 0.01 / 0.24 < SAI < F / M < 0.0451 < 0.0834 and f"{0.02 - F:.3f}" == "0.009" and round(0.009 / 0.24, 4) == 0.0375


class Bai1_0(Bai):
    def construct(self):
        self.mo("Which digits can you trust?", [r"\sqrt{1001} - \sqrt{1000} = \;?", r"\text{Keep five significant digits.}"],
                "A calculator shows ten digits. But how many of them are true? Let's find out, because every method in this course ends with that question.")
        self.bang_rong()
        self.canh("First, how do we round a value? ^Say we keep two decimals. Look only at the next digit. ^If it is 0 to 4, drop it. ^If it is 5 to 9, the last digit goes up by one. ^So a value moves to the nearest neighbour, sometimes down, and sometimes up.",
                  r"\text{keep 2 decimals: look at the 3rd}", (r"2.34\mathbf{2} \;\to\; 2.34 \qquad (0\text{ to }4:\ \text{down})", XANH), (r"2.34\mathbf{7} \;\to\; 2.35 \qquad (5\text{ to }9:\ \text{up})", CAM), r"\text{a value goes to the nearest neighbour}", td="Rounding a value", nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("How much does that cost? ^Two thirds never ends. ^Keep four decimals, and the last digit goes up to 7. ^The absolute error is the distance to the true value. ^Here it is about 3.3 × 10⁻⁵.",
                  r"\frac{2}{3} = 0.666666\ldots", (r"\approx 0.6667", XANH), r"\Delta = |\,\text{approximate} - \text{exact}\,|", (r"\Delta \approx 0.000033 < 0.00005", LUC), td="Rule 1: half a unit")
        self.canh("In general, ^rounding moves a number by at most half a unit of the last digit you keep. ^With k decimals, that is {½ × 10⁻ᵏ|one half times ten to the minus k}. ^And if the error is that small, we say that k decimals are correct.",
                  None, (r"~\Delta \le \tfrac12 \times 10^{-k}", DO), r"k = 4:\quad \Delta \le 0.00005", r"\text{then } k \text{ decimals are correct}", nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Second rule. An error is not rounded like a value. ^Suppose an error is at most one over 64. ^The calculator says 0.015625. ^Rounding it like a value rounding gives 0.0156, ^but that is smaller than the true bound. Your promise is now false. ^So always round an error bound up.",
                  r"\Delta \le \frac{1}{64}", r"= 0.015625", (r"0.0156 < 0.015625 \quad\times", DO), None, (r"\Delta \le 0.0157 \quad\checkmark", LUC), td="Rule 2: round error bounds up", nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("Third rule: do not round in the middle. ^Take one seventh, times 1000. ^With two decimals, one seventh is 0.14, and you get 140. ^The true answer is about 142.86. ^The small error was multiplied by a thousand, too. ^So keep the full value in the calculator's memory, and round once, at the end.",
                  r"\frac17 \times 1000", (r"0.14 \times 1000 = 140", DO), (r"\frac{1000}{7} = 142.857\ldots", LUC), r"0.003 \times 1000 \approx 3", (r"\text{Round once, at the end.}", XANH), td="Rule 3: round only at the end", nghi=0.8)

        # Làm tròn f và m rồi mới thế vào công thức
        self.het_hinh()
        self.bang_rong(co=54, buff=0.3)
        self.canh("Here is where it hurts in this course. ^Take the equation {ln x|natural log of x} equals 1.4, with the approximate root 4.1. ^The error is at most the size of f, over m, where m is the smallest slope. You will see why in lesson 1.2. ^On the calculator, f is 0.010987, ^and m is 0.243902.",
                  r"f(x) = \ln x - 1.4 = 0 \text{ on } [4,\,4.1], \qquad x^* = 4.1", (r"\Delta \le \frac{|f(x^*)|}{m}, \qquad m = \min |f'|", XANH), r"|f(4.1)| \approx 0.010987", r"m = \tfrac{1}{4.1} = 0.243902\ldots", td="Rounding f and m too early", nghi=0.8)
        self.het_hinh()
        g = self.bang_so(["", "|f|", "m", r"|f|/m"],
                         [[r"\text{nothing rounded}", "0.010987", "0.243902", ("0.045047", LUC)],
                          [r"\text{rounded like values}", "0.01", "0.24", ("0.041667", DO)],
                          [r"f \uparrow,\; m \downarrow", "0.02", "0.24", ("0.083333", CAM)]],
                         [4.6, 2.5, 2.5, 2.6], y=2.2, co=48, cao=0.85)
        self.dong = []
        self.canh("Now compare three students. ^The first one rounds nothing, and gets 0.045047. ^The second rounds f and m to two decimals, like values. The result is 0.041667. ^But the true root is {e^1.4|e to the power 1.4}, and the true error is 0.0448. This bound is smaller than the true error, so it is false.",
                  FadeIn(g[0]), FadeIn(g[1]), [FadeIn(g[2])], FadeIn(d1 := MathTex(r"\text{true error} = 4.1 - e^{1.4} = 0.0448 > 0.041667 \quad\times", font_size=48, color=DO).move_to([-6.1, -1.45, 0], aligned_edge=LEFT)), td="Three students, one formula", nghi=1)
        self.canh("The third student plays it safe: f up, and m down, still with two decimals. ^Now the bound is 0.083333. It is true, but it is almost twice as big.",
                  [FadeOut(d1), FadeIn(g[3])], FadeIn(d2 := MathTex(r"\frac{0.083333}{0.045047} \approx 1.85 \quad\text{(almost twice as big)}", font_size=48, color=CAM).move_to([-6.1, -1.65, 0], aligned_edge=LEFT)), nghi=1)
        self.canh("Why did it blow up? ^Rounding f added only 0.009. ^But then we divided by 0.24, and that multiplies the error by about four. ^So 0.009 became 0.0375, almost as big as the whole bound.",
                  FadeOut(d2), FadeIn(e1 := MathTex(r"0.02 - 0.010987 \approx 0.009", font_size=48).move_to([-6.1, -1.45, 0], aligned_edge=LEFT)), FadeIn(e2 := MathTex(r"\div\, 0.24 \;\approx\; \times\, 4", font_size=48, color=CAM).move_to([0.6, -1.45, 0], aligned_edge=LEFT)), FadeIn(MathTex(r"\frac{0.009}{0.24} = 0.0375 \text{ of extra error}", font_size=48, color=DO).move_to([-6.1, -2.75, 0], aligned_edge=LEFT)), nghi=1)
        self.het_hinh()
        self.bang_rong(co=54, buff=0.32)
        self.canh("So here is the right way. ^Keep all the digits of f and m, ^divide, ^and round once, at the end, upward: 0.0451. ^If you must write f and m down, keep many digits, and round f up, and m down.",
                  r"|f| \approx 0.010987, \qquad m = 0.243902\ldots", r"\frac{|f|}{m} \approx 0.045047", (r"\Delta \le 0.0451 \quad\checkmark", LUC), (r"\text{on paper:}\quad \frac{0.01099}{0.2439} = 0.04506 \;\to\; 0.0451", XANH), td="The right way", nghi=1)

        self.het_hinh()
        self.bang_rong(co=54, buff=0.28)
        self.canh("Now our problem. ^With five significant digits, the first root is 31.639, ^and the second is 31.623. ^Subtract, and only two digits are left: 0.016. ^The first three digits cancelled. This is called loss of significance.",
                  r"\sqrt{1001} \approx 31.639", r"\sqrt{1000} \approx 31.623", (r"31.639 - 31.623 = 0.016", DO), None, td="Rule 4: avoid close subtractions", nghi=0.8)
        self.canh("The cure is algebra. ^Multiply and divide by the sum of the roots. ^The top is just one. ^Now we add instead of subtracting, ^and we get 0.015807. ^The exact value begins with 0.0158074. All five digits are right.",
                  r"~\sqrt{1001}-\sqrt{1000}", r"= \frac{1001-1000}{\sqrt{1001}+\sqrt{1000}}", r"= \frac{1}{31.639 + 31.623}", (r"= \frac{1}{63.262} \approx 0.015807", LUC), r"\text{exact: } 0.0158074\ldots", td="The cure: rewrite it", nghi=1)
        self.nho([r"k \text{ decimals: } \Delta \le \tfrac12\times 10^{-k}", "#Values: nearest. Error bounds: always up.", "#Round only at the end, not f and m in the middle.", "#Avoid subtracting nearly equal numbers."],
                 "Four rules. ^Rounding costs at most half a unit of the last digit. ^A value goes to the nearest, but an error bound always goes up. ^Round only at the end, never in the middle. ^And avoid subtracting nearly equal numbers. We will use them in every lesson.")
        self.luyen([r"\sqrt{2501} - 50"], "Five significant digits: subtract directly, then rewrite.", "Your turn. Use five significant digits. First subtract directly, then rewrite it, and compare.")
