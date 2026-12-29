import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.0", ten="Rounding errors: which digits can you trust?",
    bia=("Rounding", "errors", "which digits count?", r"\sqrt{1001}-\sqrt{1000}"),
    mo_ta="Every number in numerical methods is rounded somewhere. Learn four rules that the whole course uses: how big a rounding error can be, why error bounds are rounded up, why you keep extra digits until the end, and why subtracting nearly equal numbers destroys accuracy.",
    luyen="Compute √2501 − 50 with five significant digits, first directly, then without the subtraction.",
    dap_an="√2501 ≈ 50.010, so the direct subtraction gives 0.010 (two digits at best). Rewritten: 1/(√2501 + 50) = 1/100.01 ≈ 0.0099990, and all five digits are correct.",
    the="rounding error, significant digits, absolute error, loss of significance, cancellation, error bound")


class Bai1_0(Bai):
    def construct(self):
        self.mo("Which digits can you trust?", [r"\sqrt{1001} - \sqrt{1000} = \;?", r"\text{Keep five significant digits.}"],
                "A calculator shows ten digits. But how many of them are true? Let's find out, because every method in this course ends with that question.")
        self.bang_rong()
        self.canh("Start with one rounding. ^Two thirds never ends. ^Keep four decimals, and the last digit goes up to 7. ^The absolute error is the distance to the true value. ^Here it is about 3.3 × 10⁻⁵.",
                  r"\frac{2}{3} = 0.666666\ldots", (r"\approx 0.6667", XANH), r"\Delta = |\,\text{approximate} - \text{exact}\,|", (r"\Delta \approx 0.000033 < 0.00005", LUC), td="Rule 1: half a unit")
        self.canh("In general, ^rounding moves a number by at most half a unit of the last digit you keep. ^With k decimals, that is {½ × 10⁻ᵏ|one half times ten to the minus k}. ^And if the error is that small, we say that k decimals are correct.",
                  None, (r"~\Delta \le \tfrac12 \times 10^{-k}", DO), r"k = 4:\quad \Delta \le 0.00005", r"\text{then } k \text{ decimals are correct}", nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Second rule. ^Suppose an error is at most one over 64. ^The calculator says 0.015625. ^Ordinary rounding gives 0.0156, ^but that is smaller than the true bound. Your promise is now false. ^So always round an error bound up.",
                  r"\Delta \le \frac{1}{64}", r"= 0.015625", (r"0.0156 < 0.015625 \quad\times", DO), None, (r"\Delta \le 0.0157 \quad\checkmark", LUC), td="Rule 2: round error bounds up", nghi=0.8)
        self.canh("What if the bound is a fraction, ^like the size of f, over m? ^To keep it on the safe side, round the top up, ^and round the bottom down. A smaller bottom makes a bigger fraction.",
                  r"~\Delta \le \frac{|f(x)|}{m}", (r"|f(x)|: \text{ round up } \uparrow", LUC), (r"m: \text{ round down } \downarrow", CAM), nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Third rule: do not round in the middle. ^Take one seventh, times 1000. ^With two decimals, one seventh is 0.14, and you get 140. ^The true answer is about 142.86. ^The small error was multiplied by a thousand, too. ^So keep the full value in the calculator's memory, and round once, at the end.",
                  r"\frac17 \times 1000", (r"0.14 \times 1000 = 140", DO), (r"\frac{1000}{7} = 142.857\ldots", LUC), r"0.003 \times 1000 \approx 3", (r"\text{Round once, at the end.}", XANH), td="Rule 3: round only at the end", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=54, buff=0.28)
        self.canh("Now our problem. ^With five significant digits, the first root is 31.639, ^and the second is 31.623. ^Subtract, and only two digits are left: 0.016. ^The first three digits cancelled. This is called loss of significance.",
                  r"\sqrt{1001} \approx 31.639", r"\sqrt{1000} \approx 31.623", (r"31.639 - 31.623 = 0.016", DO), None, td="Rule 4: avoid close subtractions", nghi=0.8)
        self.canh("The cure is algebra. ^Multiply and divide by the sum of the roots. ^The top is just one. ^Now we add instead of subtracting, ^and we get 0.015807. ^The exact value begins with 0.0158074. All five digits are right.",
                  r"~\sqrt{1001}-\sqrt{1000}", r"= \frac{1001-1000}{\sqrt{1001}+\sqrt{1000}}", r"= \frac{1}{31.639 + 31.623}", (r"= \frac{1}{63.262} \approx 0.015807", LUC), r"\text{exact: } 0.0158074\ldots", td="The cure: rewrite it", nghi=1)
        self.nho([r"k \text{ decimals: } \Delta \le \tfrac12\times 10^{-k}", "#Round error bounds up.", "#Round only at the end.", "#Avoid subtracting nearly equal numbers."],
                 "Four rules. ^Rounding costs at most half a unit of the last digit. ^Round error bounds up. ^Round only at the end. ^And avoid subtracting nearly equal numbers. We will use them in every lesson.")
        self.luyen([r"\sqrt{2501} - 50"], "Five significant digits: subtract directly, then rewrite.", "Your turn. Use five significant digits. First subtract directly, then rewrite it, and compare.")
