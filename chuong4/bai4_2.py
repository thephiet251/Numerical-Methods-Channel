import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="4.2", ten="Why a smaller h can give a worse derivative",
    bia=("Smaller h", "worse answer?", "rounding against the method", r"\frac{Mh}{2}+\frac{2\varepsilon}{h}"),
    mo_ta="The definition says: let h go to zero. Try it with a rounded table and the derivative gets worse. Watch the two errors fight, and find the best step h with one short formula.",
    luyen="A table has 4 decimals (ε = 5·10⁻⁵), and |f″| ≤ 1. Find the best h for the forward formula, and the error bound there.",
    dap_an="h = 2√(ε/M) = 2√(5·10⁻⁵) ≈ 0.014, and the bound is Mh/2 + 2ε/h ≈ 0.0141 (round up: 0.0142).",
    the="round-off error, truncation error, optimal step size, numerical differentiation, loss of significance")

from math import exp, log10, sqrt

H = [.1, .01, .001, .0001]
K = [round((round(exp(1 + h), 5) - round(exp(1), 5)) / h, 5) for h in H]
assert K == [2.8589, 2.732, 2.72, 2.7]
eps, M = 5e-6, 3
hs = 2 * sqrt(eps / M)
assert abs(hs - .00258) < 1e-5 and abs(M * hs / 2 + 2 * eps / hs - .00775) < 1e-5


class Bai4_2(Bai):
    def construct(self):
        self.mo("Let h go to zero?", [r"f'(x) = \lim_{h\to 0}\frac{f(x+h) - f(x)}{h}"],
                "The definition of the derivative says: let h go to zero. So the smaller the h, the better the answer. Right? Let's test it.")
        o = lambda k, m=MUC: (f"{exp(1 + H[k]):.5f}", m)
        t = self.bang_so(["h", r"e^{1+h}", r"\frac{e^{1+h} - 2.71828}{h}", r"\text{error}"], [["0.1", "3.00417", "2.8589", "0.14"], ["0.01", "2.74560", "2.7320", "0.014"], ["0.001", "2.72100", ("2.7200", LUC), ("0.0017", LUC)], ["0.0001", "2.71855", ("2.7000", DO), ("0.018", DO)]], (2, 2.6, 4.0, 2.4), x=-5.5, co=56, cao=0.98)
        self.canh("Take {eˣ|e to the x} at 1. The derivative is e, 2.71828. We use a table with five decimals. ^With h equal to 0.1, the error is 0.14. ^With 0.01, it is ten times smaller. ^With 0.001, better again. ^But with 0.0001, the error goes up! ^We made h smaller, and the answer got ten times worse.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4]), None, td="Try it", nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.4, co=58)
        self.canh("Look closely at the last row. ^The two numbers are almost equal. ^When we subtract, five digits disappear. Only 27 is left. ^And the last digit of each number was rounded. ^Then we divide by a tiny h, and that small error becomes big.",
                  None, r"2.71855 - 2.71828", (r"= 0.00027", DO), r"\text{each number is off by up to } 0.000005", (r"\frac{0.00027}{0.0001} = 2.7", DO), td="Where do the digits go?", nghi=0.8)

        self.het_hinh()
        self.bang(rong=5.6)
        self.canh("So there are two errors. ^The method itself: cutting off the limit costs M h over 2. It shrinks with h. ^And rounding: each value is off by epsilon, so we get 2 epsilon over h. It grows when h shrinks.",
                  None, (r"\text{method: } \frac{Mh}{2}", XANH), (r"\text{rounding: } \frac{2\varepsilon}{h}", DO), td="Two errors", nghi=0.6)
        D = DoThi((0, .012), (0, .02), so=(), nhan_x="h")
        a, b = (lambda h: 1.5 * h), (lambda h: 1e-5 / h)
        self.canh("Draw them. ^The blue line falls to the left. ^The red curve explodes to the left. ^The total has a lowest point, and that is the best h.",
                  FadeIn(D.hinh), [Create(D.cong(a, XANH))], [Create(D.cong(b, DO, x=(.0005, .012)))], [Create(D.cong(lambda h: a(h) + b(h), TIM, x=(.00052, .012))), FadeIn(D.diem(hs, .00775, LUC)), FadeIn(D.giong(hs, .00775))], nghi=0.8)
        self.canh("Set the two errors equal, and you get this. ^For our table, epsilon is 5 times {10⁻⁶|ten to the minus six}, and M is about 3. ^So the best h is about 0.0026. ^That is why 0.001 was good, and 0.0001 was not.",
                  (r"h_{\text{best}} = 2\sqrt{\varepsilon / M}", LUC), r"\varepsilon = 5\cdot 10^{-6},\quad M \approx 3", (r"h_{\text{best}} \approx 0.0026", LUC), None, td="The best h", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("Does a computer save you? ^It keeps about 16 digits, so the turning point moves. ^But it is still there. ^With h equal to {10⁻⁸|ten to the minus eight}, the error is tiny. ^With {10⁻¹⁵|ten to the minus fifteen}, the computer says 3.1 instead of 2.7.",
                  None, r"\varepsilon \approx 10^{-16}", None, (r"h = 10^{-8}:\quad 2.71828182", LUC), (r"h = 10^{-15}:\quad 3.10862447", DO), td="On a computer", nghi=0.8)
        self.nho([r"\text{total error} \le \dfrac{Mh}{2} + \dfrac{2\varepsilon}{h}", r"h_{\text{best}} = 2\sqrt{\varepsilon/M}", "#Subtracting nearly equal numbers destroys digits."],
                 "To recap. ^There are two errors: one from the method, one from rounding. ^The best h balances them. ^And be careful when you subtract nearly equal numbers.")
        self.luyen([r"\varepsilon = 5\cdot 10^{-5},\qquad |f''(x)| \le 1"], "Find the best h, and the error bound there.", "Your turn. The table has four decimals, and the second derivative is at most 1. Find the best h, and the error there.")
