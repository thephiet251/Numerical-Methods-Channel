import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="3.5", ten="Interpolation error: how many nodes are enough?",
    bia=("How many", "nodes?", "interpolation error", r"\frac{M_{n+1}}{(n+1)!}|\omega(x)|"),
    mo_ta="Bound the error of an interpolating polynomial before you trust it. First e^0.25 from three nodes, then: how many nodes does sin x need for four correct decimals? And why the rounding of the table puts a floor under the error.",
    luyen="f(x) = e^(−x) on [0, 1], with |ω(x)| ≤ 1. How many nodes make the error less than 10⁻⁵?",
    dap_an="All derivatives are at most 1 in size, so the error is at most 1/(n+1)!. 1/8! = 2.5·10⁻⁵ is too big, 1/9! = 2.8·10⁻⁶ works: 9 nodes.",
    the="interpolation error, error bound, number of nodes, rounding error, numerical methods")

from math import e, exp, factorial, pi

P2 = .375 + 1.648721 * .75 - 2.718282 * .125
assert abs(P2 - 1.271756) < 1e-6 and e / 6 * .046875 < .0213 and abs(exp(.25) - P2 - .01227) < 1e-5
E = {n: (pi / 2)**(n + 1) / factorial(n + 1) for n in range(5, 10)}


class Bai3_5(Bai):
    def construct(self):
        self.mo("How many nodes are enough?", [r"\sin x \text{ on } \left[0,\tfrac{\pi}{2}\right]", r"\text{error} < 10^{-4}"],
                "Tables of sine were once made by hand. How many points do you need, so that interpolation gives four correct decimals? Let's find out, using the error formula.")
        self.bang_rong(buff=0.42)
        self.canh("The error of interpolation can be bounded. ^M is the largest size of the next derivative. ^Omega is the product of the distances from x to the nodes. ^So the error is small near the nodes, and when the derivatives are small.",
                  (r"|f(x) - P_n(x)| \le \frac{M_{n+1}}{(n+1)!}\,|\omega(x)|", XANH), r"M_{n+1} = \max |f^{(n+1)}|", r"\omega(x) = (x-x_0)(x-x_1)\cdots(x-x_n)", None, td="The error bound", nghi=0.8)
        self.het_hinh()
        self.bang()
        D = DoThi((-0.1, 1.1), (0, 2.9), so=(0.25, 0.5, 1))
        Pf = lambda x: 1 + .876603 * x + .841679 * x * x
        self.canh("First, a small test. Take {eˣ|e to the x} at 0, 0.5 and 1, and estimate it at 0.25. ^The parabola gives 1.271756. ^The third derivative is at most e. ^Omega at 0.25 is about 0.0469. ^So the error is at most 0.0213. We round a bound up.",
                  [FadeIn(D.hinh), Create(D.cong(exp)), *[FadeIn(D.diem(a, exp(a), MUC)) for a in (0, .5, 1)]], [r"P_2(0.25) = 1.271756", FadeIn(D.diem(.25, Pf(.25)))], r"M_3 = e", r"|\omega| = 0.25\cdot 0.25\cdot 0.75 = 0.046875", (r"\frac{e}{6}\cdot 0.046875 \le 0.0213", DO), td="Test: three nodes", nghi=0.8)
        self.canh("The true error is 0.0123. ^It is below the bound, as promised.", r"e^{0.25} - P_2(0.25) \approx 0.0123", ("#Below the bound.", LUC), nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Now sine. Every derivative is a sine or a cosine, so M is 1. ^No distance is larger than half pi. ^So we get this simple bound. ^Now just try n, until it is small enough.",
                  r"M_{n+1} = 1", r"|\omega(x)| \le \left(\tfrac{\pi}{2}\right)^{n+1}", (r"E_n = \frac{(\pi/2)^{n+1}}{(n+1)!}", XANH), None, td="Sine: which n?", nghi=0.7)
        so = lambda v: r"%.2f\cdot 10^{%d}" % (v / 10**np.floor(np.log10(v)), np.floor(np.log10(v)))
        self.het_hinh()
        t = self.bang_so(["n", r"\text{nodes}", "E_n"], [[str(n), str(n + 1), (so(v), LUC if v < 1e-4 else MUC)] for n, v in E.items()], (1.4, 2, 4), x=-3.7, co=56, cao=0.9)
        self.canh("5 gives 0.02. ^6 and 7 are better. ^8 almost works: 1.6 times {10⁻⁴|ten to the minus four}. ^9 works. That means n plus 1, so ten nodes.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(t[2]), FadeIn(t[3])], FadeIn(t[4]), FadeIn(t[5]), nghi=0.9)

        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("But this counts only the error of the method. ^The table itself is rounded. ^Back to our test: {eˣ|e to the x} at 0.25 is a sum of the three y values, with these weights. ^Their sizes add up to 1.25. ^With two decimals, each y may be off by 0.005, so the result may be off by 0.0063.",
                  None, None, r"P_2(0.25) = 0.375\,y_0 + 0.75\,y_1 - 0.125\,y_2", r"0.375 + 0.75 + 0.125 = 1.25", (r"1.25\cdot 0.005 \le 0.0063", DO), td="Rounding: a second error", nghi=0.8)
        self.canh("So the total error has two parts. ^More nodes make the first one smaller. ^Only more digits in the table make the second one smaller. ^For four decimals of sine, a table with four decimals is not enough. Use six.",
                  (r"\text{total} \le \text{method} + \text{rounding}", XANH), None, None, ("#For a 4-decimal answer, keep 6 decimals in the table.", LUC), nghi=0.9)
        self.nho([r"|f - P_n| \le \dfrac{M_{n+1}}{(n+1)!}|\omega(x)|", "#Try n until the bound is small enough.", "#Rounded data add their own error."],
                 "To recap. ^This is the bound. ^Increase n until it is small enough, and remember that n means n plus 1 nodes. ^And rounded data add their own error.")
        self.luyen([r"f(x) = e^{-x} \text{ on } [0,1]", r"|\omega(x)| \le 1,\quad \text{error} < 10^{-5}"], "How many nodes do you need?", "Your turn. How many nodes do you need here?")
