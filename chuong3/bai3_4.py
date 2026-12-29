import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.4", ten="Newton backward: a value near the end of the table",
    bia=("Newton", "backward", "near the end of the table", r"\ln 2.8 \approx \,?"),
    mo_ta="Estimate ln 2.8 from a table with three decimals, using Newton's backward formula. Then ask the honest question: the calculator shows 1.03012, but how many of those digits can you trust?",
    luyen="e^x at x = 1.0, 1.2, 1.4, 1.6 is 2.718, 3.320, 4.055, 4.953. Use the backward formula to find e^1.5.",
    dap_an="Backward differences: 4.49, 2.0375, 0.625. e^1.5 ≈ 4.953 − 0.449 − 0.020375 − 0.001875 = 4.48175. The table has three decimals, so report 4.48 (exact 4.4817).",
    the="newton backward interpolation, divided differences, interpolation near the end, rounding error in tables")

X = [1, 1.5, 2, 2.5, 3]


def bang_ty(X, Y):
    T = [list(Y)]
    for p in range(1, len(X)):
        T.append([(T[-1][k + 1] - T[-1][k]) / (X[k + p] - X[k]) for k in range(len(X) - p)])
    return T


def lui(X, Y, x):
    T, s, q = bang_ty(X, Y), 0, 1
    ra = []
    for p in range(len(X)):
        ra.append(T[p][-1] * q)
        q *= x - X[-1 - p]
    return ra


T = bang_ty(X, [0, .405, .693, .916, 1.099])
V = lui(X, [0, .405, .693, .916, 1.099], 2.8)
Vd = lui(X, np.log(X), 2.8)
Lk = [abs(np.prod([(2.8 - a) / (b - a) for a in X if a != b])) for b in X]
assert abs(sum(V) - 1.030123) < 1e-6 and abs(sum(Vd) - 1.030293) < 1e-6 and sum(Lk) < 2.21


class Bai3_4(Bai):
    def construct(self):
        self.mo("Near the end of the table", [r"\begin{array}{c|ccccc} x & 1 & 1.5 & 2 & 2.5 & 3\\ \hline \ln x & 0 & 0.405 & 0.693 & 0.916 & 1.099\end{array}", r"\ln 2.8 = \,?"],
                "Here is a small table of logarithms, rounded to three decimals. We want the logarithm of 2.8, close to the end of the table. So let's start from the end.")
        k = lambda j: (lambda v: f"{v:.3f}" if j < 3 else f"{v:.6f}" if j == 3 else f"{v:.3f}")
        hang = [[f"{X[i]:g}"] + [((k(j)(T[j][i]).replace("-0.000", "0.000")), DO if i + j == 4 else MUC) if i + j <= 4 else "" for j in range(5)] for i in range(5)]
        t = self.bang_so(["x", "y", r"\text{order 1}", r"\text{order 2}", r"\text{order 3}", r"\text{order 4}"], hang, (1.2, 1.9, 2.2, 2.2, 2.6, 2.2), x=-6.1, co=50, cao=0.92)
        cot_ = lambda j: [FadeIn(t[i + 1][j + 1]) for i in range(5 - j)]
        self.canh("Build the divided differences, column by column. ^First order: each difference over 0.5. ^Second order: divide by 1. ^Third: by 1.5. ^Fourth: by 2. ^The backward formula uses the last number of every column, in red.",
                  [FadeIn(t[0]), *[FadeIn(r[0]) for r in t[1:]], *cot_(0)], cot_(1), cot_(2), cot_(3), cot_(4), [Indicate(t[i + 1][5 - i], color=DO) for i in range(5)], td="The table", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.42, co=56)
        self.canh("Start at the last point, 3. ^Each new factor uses the next node to the left. ^At 2.8, the first factor is −0.2. ^The next products are −0.06, −0.048 and −0.0624. ^They get small quickly. That is why we start at the end that is close to x.",
                  r"y_4 + f[x_3,x_4](x-3) + f[x_2,x_3,x_4](x-3)(x-2.5) + \cdots", None, r"x - 3 = -0.2", r"-0.2\cdot 0.3 = -0.06,\quad -0.06\cdot 0.8 = -0.048,\quad -0.048\cdot 1.3 = -0.0624", None, td="Start from the end", nghi=0.7)
        self.canh("Now add the terms. ^1.099, minus 0.0732, plus 0.0048, minus 0.0016, plus 0.0011. ^The calculator shows 1.030123.",
                  None, r"1.099 - 0.0732 + 0.0048 - 0.0016 + 0.0011232", (r"\ln 2.8 \approx 1.030123", LUC), nghi=0.9)

        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("How many of these digits can you trust? ^Every number in the table was rounded. Each may be wrong by 0.0005. ^In the final sum, the five y values are multiplied by some weights. ^The sizes of these weights add up to about 2.21. ^So the rounding alone can move our answer by 0.0012. ^The third decimal is already in doubt.",
                  None, r"|\Delta y_k| \le 0.0005", None, r"\sum |L_k(2.8)| \approx 2.21", (r"2.21\cdot 0.0005 \le 0.0012", DO), None, td="Rounding: the table is rounded", nghi=0.8)
        self.canh("And the formula has its own error. ^The true value is 1.029619. ^We are off by 0.0005. ^So write 1.03, and be honest about the rest. A table with three decimals cannot give six.",
                  None, r"\ln 2.8 = 1.029619\ldots", r"\text{error} \approx 0.0005", (r"\ln 2.8 \approx 1.03", LUC), nghi=0.9)
        self.nho(["#Near the end of the table, use Newton backward.", "#Read the last number of every column.", r"\text{A 3-decimal table} \Rightarrow \text{no 6-decimal answer.}"],
                 "To recap. ^Near the end of the table, start from the end. ^Use the last number of every column. ^And never report more digits than the table can give.")
        self.luyen([r"\begin{array}{c|cccc} x & 1.0 & 1.2 & 1.4 & 1.6\\ \hline e^x & 2.718 & 3.320 & 4.055 & 4.953\end{array}"], "Use the backward formula to find e^1.5. How many digits do you trust?", "Your turn. Use the backward formula to find {e^1.5|e to the 1.5}. How many digits do you trust?")
