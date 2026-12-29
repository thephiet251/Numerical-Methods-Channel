import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.10", ten="Least-squares line, by hand and by calculator",
    bia=("The best", "straight line", "least squares, two ways", r"y = A + Bx"),
    mo_ta="A shop's revenue over five years: draw the best straight line and forecast years 6 and 7. By hand with two equations, by calculator in one minute, and with a warning about rounding the slope before a forecast.",
    luyen="x = 0, 1, 2, 3, 4 and y = 1.1, 2.9, 5.2, 6.8, 9.1. Find the least-squares line, then the sum of squared errors S.",
    dap_an="5A + 10B = 25.1 and 10A + 30B = 70.1, so B = 1.99, A = 1.04, y = 1.04 + 1.99x and S = 0.107.",
    the="least squares, linear regression, normal equations, forecasting, calculator statistics mode")

x, y = np.arange(1, 6), np.array([12, 15, 19, 21, 25])
f = lambda t: 8.8 + 3.2 * t
S = ((f(x) - y)**2).sum()
assert np.allclose(np.polyfit(x, y, 1), [3.2, 8.8]) and abs(S - .8) < 1e-9
B, A = np.polyfit(np.arange(1, 7), [2.1, 3.9, 6.2, 7.8, 10.1, 12], 1)
assert (f"{A:.6f}", f"{B:.6f}", f"{A + 60 * B:.2f}") == ("0.046667", "1.991429", "119.53")


class Bai3_10(Bai):
    def construct(self):
        self.mo("Forecast the revenue", [r"\begin{array}{c|ccccc} \text{year } x & 1 & 2 & 3 & 4 & 5\\ \hline \text{revenue } y & 12 & 15 & 19 & 21 & 25\end{array}", r"y(6),\ y(7) = \,?"],
                "A shop writes down its revenue for five years, in billions of dong. What can it expect in years 6 and 7?")
        self.bang()
        D = DoThi((0.4, 7.4), (8, 33), so=(1, 2, 3, 4, 5, 6, 7))
        self.canh("The points almost lie on a line, but not exactly. ^So we don't force a curve through them. We look for the line that comes closest. ^Measure each vertical gap, square it, and add them all. ^The best line makes this sum as small as possible.",
                  [FadeIn(D.hinh), *[FadeIn(D.diem(a, b, MUC)) for a, b in zip(x, y)]], Create(D.cong(f, x=(.6, 5.4))), [r"S = \sum (A + Bx_k - y_k)^2", *[Create(D.doan((a, b), (a, f(a)), DO, 6)) for a, b in zip(x, y)]], (r"S \to \min", DO), td="The best line", nghi=0.7)
        self.het_hinh()
        self.bang_rong(buff=0.45)
        self.canh("Calculus turns this into two equations. ^They need only four sums. ^The x add up to 15, and their squares to 55. ^The y add up to 92, and the products to 308.",
                  (he(r"nA & + \left(\sum x\right)B & = \sum y", r"\left(\sum x\right)A & + \left(\sum x^2\right)B & = \sum xy"), XANH), None, r"\sum x = 15,\qquad \sum x^2 = 55", r"\sum y = 92,\qquad \sum xy = 12+30+57+84+125 = 308", td="Two equations", nghi=0.7)
        self.canh("So this is our system. ^B is 3.2, ^and A is 8.8.",
                  "~" + he("5A & + 15B & = 92", "15A & + 55B & = 308"), r"B = \frac{5\cdot 308 - 15\cdot 92}{5\cdot 55 - 15^2} = \frac{160}{50} = 3.2", r"A = \frac{92 - 15\cdot 3.2}{5} = 8.8", nghi=0.8)
        self.canh("The line is 8.8 plus 3.2 x. ^For year 6, it gives 28. ^For year 7, 31.2. ^But this is a forecast. It is only as good as the trend.",
                  "~" + r"y = 8.8 + 3.2x", (r"y(6) = 28.0", LUC), (r"y(7) = 31.2", LUC), None, td="Forecast", nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("On the calculator, this takes one minute. ^Open the statistics mode, and choose the line y equals a plus b x. ^Type the two columns. ^Then ask for the regression: a is 8.8, and b is 3.2.",
                  None, r"\text{STAT} \;\to\; y = a + bx", r"\text{type the columns } x \text{ and } y", (r"a = 8.8,\qquad b = 3.2", LUC), td="By calculator", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("Our numbers were nice. Usually they are not. ^Another table gave this slope, with six decimals. ^Say you round it to 2, and use it at 60. ^The full line gives 119.53. ^The rounded one gives 120.05. ^A small error in the slope is multiplied by x. So far away, it is not small any more.",
                  None, r"y = 0.046667 + 1.991429\,x", (r"y = 0.05 + 2x", DO), r"x = 60:\quad 119.53", (r"x = 60:\quad 120.05", DO), (r"\text{error} \approx 0.0086\cdot 60 \approx 0.5", DO), td="Rounding the slope", nghi=0.8)
        self.canh("So use the stored a and b for the forecast, not the rounded ones. ^Then round the forecast itself. The revenue was given in whole billions, so say about 31, not 31.2000.",
                  None, ("#Store a and b. Round only the forecast.", LUC), nghi=0.9)
        self.nho([r"nA + \left(\sum x\right)B = \sum y", r"\left(\sum x\right)A + \left(\sum x^2\right)B = \sum xy", r"\text{an error in } B \text{ is multiplied by } x"],
                 "To recap. ^First equation: add the data. ^Second equation: multiply by x, then add. ^And don't round the slope before a forecast.")
        self.luyen([r"\begin{array}{c|ccccc} x & 0 & 1 & 2 & 3 & 4\\ \hline y & 1.1 & 2.9 & 5.2 & 6.8 & 9.1\end{array}"], "Find the best line, then the sum of squared errors S.", "Your turn. Find the best line, then the sum of squared errors.")
