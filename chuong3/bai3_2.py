import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.2", ten="One value only? The fast Lagrange table",
    bia=("Need one", "value only?", "the fast Lagrange table", r"y(2.5) = \,?"),
    mo_ta="If you only need one value, do not expand the polynomial. A small table of differences gives y(2.5) from four points in under two minutes, and it shows exactly where rounding hurts.",
    luyen="x = 1, 2, 4, 5 and y = 3, 1, 2, 6. Use the table to find y(3).",
    dap_an="D = −24, 6, 6, −24 and ω = 4, so y(3) ≈ 4(−3/24 + 1/6 + 2/6 − 6/24) = 0.5.",
    the="lagrange interpolation, fast lagrange table, interpolation at a point, numerical methods")

X, Y, x = [1, 2, 3, 5], [2, -1, 3, 4], 2.5
D = [np.prod([X[k] - X[j] if j != k else x - X[k] for j in range(4)]) for k in range(4)]
w = np.prod([x - a for a in X])
S = sum(b / d for b, d in zip(Y, D))
assert np.allclose(D, [-12, 1.5, 2, -60]) and abs(w - .9375) < 1e-12 and abs(S - .6) < 1e-12
X2, Y2 = [1, 2, 4, 5], [3, 1, 2, 6]
D2 = [np.prod([X2[k] - X2[j] if j != k else 3 - X2[k] for j in range(4)]) for k in range(4)]
assert np.allclose(D2, [-24, 6, 6, -24]) and abs(4 * sum(b / d for b, d in zip(Y2, D2)) - .5) < 1e-12


class Bai3_2(Bai):
    def construct(self):
        self.mo("One value, no polynomial", [r"\begin{array}{c|cccc} x & 1 & 2 & 3 & 5\\ \hline y & 2 & -1 & 3 & 4\end{array}", r"y(2.5) = \,?"],
                "Four points, and one question: the value at 2.5. Expanding a cubic would take a while. If you only need one value, there is a much faster way.")
        o = lambda s, m=MUC: (s, m)
        hang = [["1", o("1.5", DO), "-1", "-2", "-4", o("-12", XANH)], ["2", "1", o("0.5", DO), "-1", "-3", o("1.5", XANH)],
                ["3", "2", "1", o("-0.5", DO), "-2", o("2", XANH)], ["5", "4", "3", "2", o("-2.5", DO), o("-60", XANH)]]
        t = self.bang_so(["", "1", "2", "3", "5", r"D_k"], hang, (1.3, 1.8, 1.8, 1.8, 1.8, 2.2), x=-5.6, co=56, cao=0.95)
        self.canh("Write the nodes across the top and down the side. ^Each entry is the row number minus the column number. So row 1 is −1, −2, −4. ^Do the same in every row. ^On the diagonal that would be 0. ^So there we write 2.5 minus the node instead.",
                  [FadeIn(t[0]), *[FadeIn(r[0]) for r in t[1:]]], [FadeIn(t[1][j]) for j in (2, 3, 4)],
                  [FadeIn(t[i + 1][j + 1]) for i in range(1, 4) for j in range(4) if i != j], None, [FadeIn(t[k + 1][k + 1]) for k in range(4)], td="Build the table", nghi=0.8)
        self.canh("Now multiply along each row. ^1.5 times −1, times −2, times −4, is −12. ^The other rows give 1.5, 2, and −60. ^Last, multiply down the diagonal. We call it omega, and it is 0.9375.",
                  None, FadeIn(t[1][5]), [FadeIn(r[5]) for r in t[2:]], FadeIn(MathTex(r"\omega = 1.5\cdot 0.5\cdot(-0.5)\cdot(-2.5) = 0.9375", font_size=54, color=DO).move_to([0, -2.7, 0])), td="Multiply", nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.5)
        self.canh("The value is omega, times the sum of y over D. ^Put in the numbers. ^The sum is 0.6. ^So y at 2.5 is about 0.5625.",
                  r"y(x) = \omega\left(\frac{y_0}{D_0}+\frac{y_1}{D_1}+\frac{y_2}{D_2}+\frac{y_3}{D_3}\right)", r"= 0.9375\left(\frac{2}{-12}+\frac{-1}{1.5}+\frac{3}{2}+\frac{4}{-60}\right)", r"= 0.9375\cdot 0.6", (r"y(2.5) \approx 0.5625", LUC), td="Add them up", nghi=0.8)
        self.canh("Why does it work? ^Omega over D k is exactly the Lagrange piece number k. The missing factor cancels. So this is the same cubic, without the algebra.",
                  None, ("~" + r"\frac{\omega}{D_k} = L_k(x)", XANH), nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Where can rounding hurt? ^The products in the table are exact. ^The divisions are not. ^Round each one to two decimals, and the sum is 0.59, not 0.6. ^The answer becomes 0.553. The second decimal is already wrong.",
                  None, r"D_k,\ \omega:\ \text{exact}", r"-0.1667 - 0.6667 + 1.5 - 0.0667 = 0.6", (r"-0.17 - 0.67 + 1.5 - 0.07 = 0.59", DO), (r"0.9375\cdot 0.59 = 0.553", DO), td="Rounding: the divisions", nghi=0.8)
        self.canh("So type the whole sum in one line, and let the calculator keep all its digits. ^Round once, at the very end.",
                  None, ("#One line on the calculator. Round once, at the end.", LUC), nghi=0.8)
        self.nho([r"\text{off the diagonal: } x_k - x_j", r"\text{on the diagonal: } x - x_k", r"y \approx \omega \sum \dfrac{y_k}{D_k}"],
                 "To recap. ^Off the diagonal, row minus column. ^On the diagonal, x minus the node. ^Multiply the rows, and combine. Round only at the end.")
        self.luyen([r"\begin{array}{c|cccc} x & 1 & 2 & 4 & 5\\ \hline y & 3 & 1 & 2 & 6\end{array}"], "Use the table to find y(3).", "Your turn. Use the table to find y at 3.")
