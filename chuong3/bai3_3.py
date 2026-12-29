import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.3", ten="Newton's divided differences, and adding a point",
    bia=("Newton's", "divided differences", "adding a point is easy", r"f[x_0,x_1,x_2]"),
    mo_ta="Interpolate three points with Newton's divided differences, then add a fourth point without starting over. One new diagonal, one new term. And see how a rounded coefficient grows into a large error far from the nodes.",
    luyen="x = 0, 1, 2, 4 and y = 2, 3, 6, 18. Find y(3). Then add the point (5, 30), and find y(3) again.",
    dap_an="N₃(x) = 2 + x + x(x − 1), so y(3) = 11 (the third difference is 0). With (5, 30) the new term is 0.05·x(x − 1)(x − 2)(x − 4), so y(3) = 10.7.",
    the="newton interpolation, divided differences, adding a data point, forward newton")

N2 = lambda x: 1 + 2 * (x - 1) - 5 / 6 * (x - 1) * (x - 2)
N3 = lambda x: N2(x) + 7 / 12 * (x - 1) * (x - 2) * (x - 4)
assert abs(N3(5) - 6) < 1e-9 and abs(N3(3) - 13 / 6) < 1e-9
assert abs(N2(10) + 41) < 1e-9 and abs(1 + 18 - .83 * 72 + 40.76) < 1e-9


class Bai3_3(Bai):
    def construct(self):
        self.mo("A new point arrives", [r"\begin{array}{c|ccc} x & 1 & 2 & 4\\ \hline y & 1 & 3 & 2\end{array}", r"\text{then add } (5,\,6)"],
                "Find y at 3 from three points. Then a fourth measurement arrives. With Lagrange, you would start all over again. With Newton, you add one term.")
        t = self.bang_so(["x", "y", r"\text{order 1}", r"\text{order 2}", r"\text{order 3}"], [["1", ("1", XANH), ("2", XANH), (r"-\tfrac56", XANH), (r"\tfrac7{12}", DO)], ["2", "3", r"-\tfrac12", (r"\tfrac32", DO), ""], ["4", "2", ("4", DO), "", ""], [("5", DO), ("6", DO), "", "", ""]],
                         (1.5, 1.8, 2.4, 2.4, 2.4), x=-5.3, co=58, cao=1.0)
        self.canh("Write the points in two columns. ^The first differences are slopes. 3 minus 1, over 2 minus 1, is 2. ^2 minus 3, over 4 minus 2, is minus one half. ^For the second order, subtract the slopes, and divide by the whole width, 4 minus 1. ^That is minus five sixths.",
                  [FadeIn(t[0][:4]), FadeIn(t[0][5]), *[FadeIn(t[k][:2]) for k in (1, 2, 3)]], FadeIn(t[1][2]), FadeIn(t[2][2]), None, FadeIn(t[1][3]), td="Divided differences", nghi=0.9)
        self.het_hinh()
        self.bang()
        D = DoThi((0.4, 5.4), (-1, 7), so=(1, 2, 3, 4, 5))
        self.canh("The top row gives the coefficients: 1, 2, and minus five sixths. ^Start at the first point. ^Add the slope term. ^Add the curved term. ^This is the parabola through the three points. ^At 3, it gives ten thirds, about 3.3333.",
                  FadeIn(D.hinh), r"N_2(x) = 1", r"\quad + 2(x-1)", r"\quad - \tfrac56 (x-1)(x-2)", [Create(D.cong(N2)), *[FadeIn(D.diem(a, b)) for a, b in ((1, 1), (2, 3), (4, 2))]],
                  [r"N_2(3) = 1 + 4 - \tfrac53 \approx 3.3333", FadeIn(D.diem(3, 10 / 3, XANH))], td="Newton's formula", nghi=0.8)
        self.canh("Now the new point, 5 and 6. ^Nothing we wrote has to change. ^We need just one more term, which is 0 at the old points.",
                  FadeIn(D.diem(5, 6, DO)), None, (r"+\, c\,(x-1)(x-2)(x-4)", DO), td="Add a point", nghi=0.7)
        self.het_hinh()
        self.canh("Go back to the table, and add one row. ^The new slope is 4. ^Next, 4 plus one half, over 3, gives three halves. ^And then three halves plus five sixths, over 4. That is seven twelfths. ^Only this new diagonal had to be computed.",
                  [FadeIn(t[0]), *[FadeIn(t[k][:2]) for k in (1, 2, 3, 4)], FadeIn(t[1][2]), FadeIn(t[1][3]), FadeIn(t[2][2])], FadeIn(t[3][2]), FadeIn(t[2][3]), FadeIn(t[1][4]), None, nghi=0.8)
        self.het_hinh()
        self.bang()
        self.canh("The new curve bends to catch the new point. ^At 3, the extra term is seven twelfths, times 2, times 1, times −1. ^So the value drops to about 2.1667.",
                  [FadeIn(D.hinh), FadeIn(D.cong(N2, NHAT, day=4)), Create(D.cong(N3, DO)), *[FadeIn(D.diem(a, b)) for a, b in ((1, 1), (2, 3), (4, 2), (5, 6))]],
                  r"N_3(3) = \tfrac{10}{3} + \tfrac7{12}\cdot 2\cdot 1\cdot(-1)", [(r"N_3(3) = \tfrac{13}{6} \approx 2.1667", LUC), FadeIn(D.diem(3, 13 / 6, LUC))], nghi=0.9)

        self.het_hinh()
        self.bang_rong()
        self.canh("Now rounding. Suppose you write −0.83 for minus five sixths. ^At 3, the error is less than 0.01. ^But at 10, the coefficient is multiplied by 9 times 8. ^The exact value is −41, and you get −40.76. ^The farther from the nodes, the more a rounded coefficient costs. So keep the fraction.",
                  (r"-\tfrac56 \;\to\; -0.83", DO), r"x = 3:\quad 3.3333 \to 3.34", r"x = 10:\quad (x-1)(x-2) = 72", (r"x = 10:\quad -41 \to -40.76", DO), "#Keep the fraction, and stay near the nodes.", td="Rounding a coefficient", nghi=0.8)
        self.nho([r"\text{difference of neighbours} \div \text{width in } x", r"N(x) = y_0 + f[x_0,x_1](x-x_0) + \cdots", "#A new point adds one term.", "#A rounded coefficient costs more far away."],
                 "To recap. ^Divide the difference of neighbours by the whole width in x. ^The top row gives the coefficients. ^A new point adds only one term. ^And do not round the coefficients.")
        self.luyen([r"\begin{array}{c|cccc} x & 0 & 1 & 2 & 4\\ \hline y & 2 & 3 & 6 & 18\end{array}", r"\text{then add } (5,\,30)"], "Find y(3), before and after the new point.", "Your turn. Find y at 3. Then add the point 5, 30, and find it again.")
