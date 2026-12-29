import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.12", ten="Least-squares parabola and other two-term models",
    bia=("Best parabola", "and more", "least squares for any shape", r"A + Bx + Cx^2,\ \ Ax + \tfrac{B}{x}"),
    mo_ta="Some data bend. Fit a parabola, and compare it with the best straight line. Then fit Ax + B/x with the same recipe, and see why rounding the coefficients can cost more than the whole fitting error.",
    luyen="x = 1, 2, 4, 5 and y = 5.1, 3.0, 2.1, 1.8. Fit f(x) = A + B/x.",
    dap_an="4A + 1.95B = 12.0 and 1.95A + 1.3525B = 7.485, so A ≈ 1.0166 and B ≈ 4.0684.",
    the="least squares parabola, quadratic regression, normal equations, linear models, curve fitting")

x, y = np.arange(6), np.array([2.1, 1.2, 1.1, 2.2, 4.8, 8.1])
C, B, A = np.polyfit(x, y, 2)
f = lambda t: A + B * t + C * t * t
b1, a1 = np.polyfit(x, y, 1)
S2, S1 = ((f(x) - y)**2).sum(), ((a1 + b1 * x - y)**2).sum()
assert (f"{A:.4f}", f"{B:.4f}", f"{C:.4f}", f"{S2:.4f}", f"{S1:.4f}") == ("2.1500", "-1.6421", "0.5679", "0.0563", "12.0949")
r = lambda t: 2.2 - 1.6 * t + .6 * t * t
Sr = ((r(x) - y)**2).sum()
assert f"{Sr:.2f}" == "2.03"
q = np.linalg.solve([[55, 5], [5, (1 / np.arange(1, 6)**2).sum()]], [114.8, 13.453333])
assert abs(q[0] - 1.8155) < 1e-4 and abs(q[1] - 2.9899) < 1e-4


class Bai3_12(Bai):
    def construct(self):
        self.mo("When a line is not enough", [r"\begin{array}{c|cccccc} x & 0 & 1 & 2 & 3 & 4 & 5\\ \hline y & 2.1 & 1.2 & 1.1 & 2.2 & 4.8 & 8.1\end{array}", r"f(x) = A + Bx + Cx^2"],
                "These data go down, and then up. No straight line can follow that. So let's fit the best parabola.")
        self.bang(rong=5.9)
        D = DoThi((-0.2, 5.4), (-0.6, 9), so=(1, 2, 3, 4, 5))
        pt = [FadeIn(D.diem(a, b, MUC)) for a, b in zip(x, y)]
        self.canh("First, always look at the points. ^The best line misses them badly. Its sum of squared errors is about 12. ^A parabola should do much better.",
                  [FadeIn(D.hinh), *pt], [Create(D.cong(lambda t: a1 + b1 * t, NHAT)), (r"\text{line: } S = 12.09", NHAT)], None, td="Look first", nghi=0.7)
        self.het_hinh()
        self.bang_rong(co=56, buff=0.42)
        self.canh("The recipe is the same as for the line. ^First equation: just add everything. ^Second equation: multiply by x, then add. ^Third one: multiply by x squared, then add.",
                  None, r"nA + \left(\sum x\right)B + \left(\sum x^2\right)C = \sum y", r"\left(\sum x\right)A + \left(\sum x^2\right)B + \left(\sum x^3\right)C = \sum xy", r"\left(\sum x^2\right)A + \left(\sum x^3\right)B + \left(\sum x^4\right)C = \sum x^2y", td="Three equations", nghi=0.7)
        self.canh("Put in the sums. ^Solve it on the calculator, or by elimination. ^Here is our parabola.",
                  "~" + he("6A & + 15B & + 55C & = 19.5", "15A & + 55B & + 225C & = 69.7", "55A & + 225B & + 979C & = 304.7"), r"A = 2.1500,\quad B = -1.6421,\quad C = 0.5679", (r"f(x) = 2.1500 - 1.6421x + 0.5679x^2", LUC), nghi=0.8)
        self.het_hinh()
        self.bang(rong=5.9)
        self.canh("It follows the points closely. ^The sum of squared errors falls from 12 to 0.056.",
                  [FadeIn(D.hinh), *[FadeIn(D.diem(a, b, MUC)) for a, b in zip(x, y)], Create(D.cong(f, LUC)), FadeIn(D.cong(lambda t: a1 + b1 * t, NHAT, day=3)), (r"\text{line: } S = 12.09", NHAT)], (r"\text{parabola: } S = 0.056", LUC), td="Compare", nghi=0.8)
        self.canh("Now round the coefficients to one decimal. ^The curve lifts away from the points on the right. ^S jumps to 2.03. That is 36 times worse. ^The reason is x squared. At 5, an error in C is multiplied by 25. ^So keep four decimals in the coefficients.",
                  (r"2.2 - 1.6x + 0.6x^2", DO), Create(D.cong(r, DO, day=4)), (r"\text{rounded: } S = 2.03", DO), r"x = 5:\quad 25\,\Delta C", ("#Keep four decimals.", LUC), td="Rounding the coefficients", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=54, buff=0.36)
        self.canh("The same recipe works for any two building blocks, p and q. ^Multiply by p and add. Multiply by q and add. ^For example, fit A x plus B over x. ^Then p times q is always 1.",
                  r"f = A\,p(x) + B\,q(x)", (he(r"\left(\sum p^2\right)A & + \left(\sum pq\right)B & = \sum py", r"\left(\sum pq\right)A & + \left(\sum q^2\right)B & = \sum qy"), XANH), r"f = Ax + \frac Bx:\quad p = x,\ q = \tfrac1x", r"pq = 1 \;\Rightarrow\; \sum pq = n", td="Any two functions", nghi=0.8)
        self.canh("Take these five points. ^The sums give this system. Keep the decimals of the fractions. ^A is about 1.8155, and B about 2.9899.",
                  "~" + r"\begin{array}{c|ccccc} x & 1 & 2 & 3 & 4 & 5\\ \hline y & 5.2 & 4.4 & 6.1 & 8.0 & 10.1\end{array}", he("55A & + 5B & = 114.8", "5A & + 1.463611B & = 13.453333"), (r"f(x) = 1.8155\,x + \frac{2.9899}{x}", LUC), nghi=0.9)
        self.nho(["#Plot the points before you choose a model.", r"\text{multiply by } 1,\ x,\ x^2,\ \text{and add}", r"\text{keep 4 decimals: } \Delta C \text{ is multiplied by } x^2"],
                 "To recap. ^Plot the points, then choose the model. ^Multiply by each building block, and add. ^And keep enough digits in the coefficients.")
        self.luyen([r"\begin{array}{c|cccc} x & 1 & 2 & 4 & 5\\ \hline y & 5.1 & 3.0 & 2.1 & 1.8\end{array}", r"f(x) = A + \frac Bx"], "Find A and B.", "Your turn. Fit A plus B over x to these four points.")
