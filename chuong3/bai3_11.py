import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.11", ten="Fit y = a·e^(bx) and y = a·x^b with a straight line",
    bia=("Fit a", "growth curve", "with a straight line", r"y = ae^{bx},\ y = ax^b"),
    mo_ta="Bacteria grow, and the points do not lie on a line. Take logarithms and they do. Fit an exponential and a power law with ordinary least squares, and see what rounding b does to a forecast.",
    luyen="x = 0, 1, 2, 3 and y = 2.0, 3.3, 5.4, 9.0. Fit y = a·e^(bx).",
    dap_an="ln y = 0.6920 + 0.5005x, so a ≈ 1.998 and y ≈ 1.998·e^(0.5005x).",
    the="exponential regression, power law fit, linearization, logarithm, least squares, bacteria growth")

from math import exp

X, Y = np.arange(5), np.array([3, 4.9, 8.2, 13.5, 22.3])
B, A = np.polyfit(X, np.log(Y), 1)
assert (f"{A:.4f}", f"{B:.4f}", f"{exp(A):.4f}", f"{exp(A + 5 * B):.2f}") == ("1.0948", "0.5025", "2.9885", "36.87")
B2, A2 = np.polyfit(np.log([1, 2, 4, 8]), np.log([2, 5.6, 16.1, 45]), 1)
assert abs(B2 - 1.5) < 1e-3 and abs(exp(A2) - 1.9954) < 1e-4
print(exp(A + 10 * B), 2.99 * exp(5), 2.99 * exp(2.5))


class Bai3_11(Bai):
    def construct(self):
        self.mo("Bacteria: how many after 5 hours?", [r"\begin{array}{c|ccccc} x \text{ (hours)} & 0 & 1 & 2 & 3 & 4\\ \hline y \text{ (thousands)} & 3.0 & 4.9 & 8.2 & 13.5 & 22.3\end{array}", r"y = a\,e^{bx}"],
                "Bacteria grow in a dish. We count them every hour. The points curve upward, so a straight line will not do. Or will it?")
        self.bang(rong=5.9)
        D = DoThi((-0.2, 5.3), (0, 40), so=(1, 2, 3, 4, 5))
        E = DoThi((-0.2, 5.3), (0, 4), so=(1, 2, 3, 4, 5))
        self.canh("Each hour, the number grows by about the same factor. That suggests an exponential. ^Take logarithms on both sides. ^The product becomes a sum. ^This is a straight line in x.",
                  [FadeIn(D.hinh), *[FadeIn(D.diem(a, b, MUC)) for a, b in zip(X, Y)], r"y = a\,e^{bx}"], None, r"\ln y = \ln a + bx", (r"Y = A + Bx,\quad Y = \ln y", XANH), td="Take logarithms", nghi=0.8)
        self.het_hinh()
        self.canh("Look at the logarithms of the data. ^They lie almost perfectly on a line. ^So now we use the least-squares line that we already know.",
                  [FadeIn(E.hinh), FadeIn(E.nhan(r"\ln y", 0.35, 3.9, DOWN, NHAT, 34))], [FadeIn(E.diem(a, np.log(b), MUC)) for a, b in zip(X, Y)], Create(E.cong(lambda t: A + B * t, LUC)), nghi=0.6)
        self.canh("Here are the logs. ^The sums give two equations. ^A is 1.0948, and B is 0.5025.",
                  r"1.0986,\ 1.5892,\ 2.1041,\ 2.6027,\ 3.1046", he("5A & + 10B & = 10.4992", "10A & + 30B & = 26.0239"), (r"A = 1.0948,\quad B = 0.5025", LUC), td="Fit the line", nghi=0.8)
        self.het_hinh()
        self.bang(rong=5.9)
        self.canh("Now go back. ^b is B. But a is e to the A, not A itself. ^So this is the model. ^After 5 hours, it predicts about 36.9 thousand.",
                  [FadeIn(D.hinh), *[FadeIn(D.diem(a, b, MUC)) for a, b in zip(X, Y)]], r"a = e^A = e^{1.0948} \approx 2.9885", [(r"y \approx 2.9885\,e^{0.5025x}", LUC), Create(D.cong(lambda t: exp(A + B * t), LUC))], [r"y(5) \approx 36.87", FadeIn(D.diem(5, exp(A + 5 * B)))], td="Go back", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("For a power law, the trick is the same. ^Now the logarithm of x appears, too. So take logs of both columns. ^These data, for example, ^give B equal to 1.5, and a about 2.",
                  r"y = a\,x^b", (r"\ln y = \ln a + b\ln x", XANH), r"\begin{array}{c|cccc} x & 1 & 2 & 4 & 8\\ \hline y & 2.0 & 5.6 & 16.1 & 45.0\end{array}", (r"b = 1.500,\quad a = e^{0.6909} = 1.995", LUC), td="The power law", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("Now rounding. In the exponent, small errors become big. ^Write b as 0.50 instead of 0.5025. ^At 5 hours you lose about 1 percent: 36.43 instead of 36.87. ^At 10 hours, you get 444 instead of 455. That is 11 thousand bacteria missing. ^An error in b is multiplied by x, and then it becomes a relative error.",
                  None, (r"b = 0.5025 \;\to\; 0.50", DO), r"x = 5:\quad 36.87 \to 36.43", (r"x = 10:\quad 455 \to 444", DO), (r"\frac{\Delta y}{y} \approx x\,\Delta b", XANH), td="Rounding in the exponent", nghi=0.8)
        self.canh("The logs need care, too. ^An error of 0.01 in A means 1 percent in a. ^So keep at least four decimals in the logs, and store A and B in the calculator.",
                  None, (r"\Delta A = 0.01 \;\Rightarrow\; a \text{ off by } 1\%", XANH), ("#Keep 4 decimals or more in the logs.", LUC), nghi=0.8)
        self.nho([r"y = ae^{bx}:\quad \ln y = \ln a + bx", r"y = ax^b:\quad \ln y = \ln a + b\ln x", r"a = e^A", "#Do not round b before you forecast."],
                 "To recap. ^For the exponential, take the log of y. ^For the power law, take both logs. ^Go back with e to the A. ^And don't round b before the forecast.")
        self.luyen([r"\begin{array}{c|cccc} x & 0 & 1 & 2 & 3\\ \hline y & 2.0 & 3.3 & 5.4 & 9.0\end{array}", r"y = a\,e^{bx}"], "Find a and b.", "Your turn. Fit an exponential to these four points.")
