import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.6", ten="Condition number: a 0.05% change, a 100% error",
    bia=("0.05% change,", "100% error", "the condition number", r"k(A)=\|A\|\,\|A^{-1}\|"),
    mo_ta="Two systems differ by 0.001 on the right side, and their solutions are completely different. See why in a picture, measure it with the condition number, learn why k is rounded up, and use a simple rule to tell how many digits rounding will cost you.",
    luyen="A = [3 1; 1 2], B = (4, 3), and each entry of B has an error of at most 0.03. Bound the relative error of X in the ∞-norm.",
    dap_an="k∞(A) = 4 × 4/5 = 3.2 and 0.03/4 = 0.0075, so the relative error is at most 0.024, that is 2.4%.",
    the="condition number, ill conditioned system, stability, relative error, hilbert matrix, rounding error")

A = np.array([[1, 1], [1, 1.001]])
assert abs(np.linalg.cond(A, np.inf) - 4004.001) < 1e-3
H = np.array([[1 / (i + j + 1) for j in range(3)] for i in range(3)])
assert abs(np.linalg.cond(H, np.inf) - 748) < 1e-6
assert abs(np.linalg.cond(np.array([[4, 1, 0], [1, 4, 1], [0, 1, 4]]), np.inf) - 18 / 7) < 1e-9


class Bai2_6(Bai):
    def construct(self):
        self.mo("Almost the same system", [he("x_1 & + x_2 & = 2", "x_1 & + 1.001x_2 & = 2.001") + r"\qquad" + he("x_1 & + x_2 & = 2", "x_1 & + 1.001x_2 & = 2.002")],
                "Only one digit is different, in the third decimal. How different can the two solutions be?")
        self.bang_rong()
        self.canh("The first system has the solution 1, 1. ^You can check it in your head. ^The second one has the solution 0, 2. ^We changed the right side by 0.05 percent, ^and the solution changed by 100 percent.",
                  (r"X = (1,\ 1)", XANH), None, (r"\tilde X = (0,\ 2)", DO), r"\frac{\|\Delta B\|}{\|B\|} = \frac{0.001}{2.001} \approx 0.05\%", (r"\frac{\|\Delta X\|}{\|X\|} = \frac{1}{1} = 100\%", DO), td="Compare the solutions", nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 5.6)
        D = DoThi((-0.6, 2.6), (-0.5, 2.7), khung=(0.6, 6.4, -3.2, 2.4), so=())
        s1 = lambda x: 2 - x
        s2 = lambda x: 2 - x + 0.28 * (x - 1)
        s3 = lambda x: 2 - x + 0.28 * x
        self.canh("Here is the reason, drawn with a larger angle so that we can see it. ^Each equation is a line. The two lines are almost parallel. ^Move one of them just a little, ^and the crossing point slides far away.",
                  [FadeIn(D.hinh)], [Create(D.cong(s1, XANH)), Create(D.cong(s2, CAM)), FadeIn(D.diem(1, 1, XANH, 0.11))], Create(D.cong(s3, DO)), [FadeIn(D.diem(0, 2, DO, 0.11)), Create(Arrow(D.p(.93, 1.2), D.p(.1, 2.05), color=DO, buff=0.05, stroke_width=5))], td="Nearly parallel lines", nghi=0.8)
        self.canh("In such a system, small changes in the data become big changes in the solution. ^We call it ill-conditioned.", (r"\text{small change in } B", XANH), (r"\Rightarrow \text{big change in } X", DO), nghi=0.7)

        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("One number measures this: ^the norm of A, times the norm of its inverse. ^The relative error of X is at most k times the relative error of B. ^For our matrix, the norm of A is 2.001, and the norm of the inverse is 2001. ^So k is a little over 4004. That is a lot.",
                  None, (r"k(A) = \|A\|\,\|A^{-1}\|", XANH), r"\frac{\|\Delta X\|}{\|X\|} \le k(A)\,\frac{\|\Delta B\|}{\|B\|}", r"\|A\|_\infty = 2.001,\quad \|A^{-1}\|_\infty = 2001", (r"k_\infty(A) = 4004.001", DO), td="The condition number", nghi=0.9)
        self.canh("A good matrix has k close to one. ^For this one, k is only 18 over 7. That is 2.5714 and so on.",
                  None, [r"~A = " + mt("4 1 0; 1 4 1; 0 1 4"), r"k_\infty(A) = 6\times\frac37 = \frac{18}{7} = 2.5714\ldots"], td="A good matrix", nghi=0.8)

        # k nằm trong cận sai số nên phải làm tròn lên
        G = np.array([[4, 1, 0], [1, 4, 1], [0, 1, 4.]]); dB = np.array([-.06, .06, -.06])
        assert (G @ [1, 1, 1] == [5, 6, 5]).all()
        e = np.abs(np.linalg.solve(G, dB)).max() * 100
        assert abs(e - 18 / 7) < 1e-9 and 2.57 < e < 2.58
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("How do we round k? Test it. ^Here is a system with solution 1, 1, 1. ^Change B by 0.06, with these signs. That is 1 percent of 6. ^Then X changes by exactly 2.5714 percent. The worst case really happens.",
                  None, r"B = (5,\,6,\,5) \;\Rightarrow\; X = (1,\,1,\,1)", r"\Delta B = (-0.06,\;0.06,\;{-0.06}):\quad \frac{\|\Delta B\|_\infty}{\|B\|_\infty} = \frac{0.06}{6} = 1\%", r"\frac{\|\Delta X\|_\infty}{\|X\|_\infty} = 2.5714\ldots\%", td="Round k up", nghi=0.7)
        self.canh("^With k rounded to 2.57, the bound says 2.57 percent. The true error is bigger, so the bound is wrong. ^Rounded up to 2.58, it is safe. ^So k is like the norm of A: in a bound, always round it up.",
                  (r"k \approx 2.57:\quad 2.57\% \;<\; 2.5714\ldots\% \quad\text{wrong}", DO), (r"k \approx 2.58:\quad 2.58\% \;>\; 2.5714\ldots\% \quad\text{safe}", LUC), (r"\text{In a bound: round } k(A) \text{ up } \uparrow", CAM), nghi=1)

        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("Now rounding. ^Every number in your calculator is already rounded, so there is always a small error in the data. ^Here is a useful rule. If k is about ten to the power p, you can lose p digits. ^With k about 4000, that is almost four digits. ^If you work with five digits, only one or two are left.",
                  None, None, (r"k \approx 10^p \;\Rightarrow\; \text{lose about } p \text{ digits}", XANH), r"k \approx 4\times 10^3 \;\Rightarrow\; 3 \text{ to } 4 \text{ digits lost}", (r"5 \text{ digits in} \;\to\; 1 \text{ or } 2 \text{ digits out}", DO), td="Rounding: how many digits are lost?", nghi=0.9)
        self.canh("And looks can deceive. ^This matrix has small, simple entries. ^But its condition number is 748. ^Write one third as 0.333, and the solution already moves.",
                  None, r"~H_3 = \begin{bmatrix}1&\frac12&\frac13\\[6pt] \frac12&\frac13&\frac14\\[6pt] \frac13&\frac14&\frac15\end{bmatrix}", (r"k_\infty(H_3) = \frac{11}{6}\times 408 = 748", DO), None, td="Looks can deceive", nghi=0.8)
        self.nho([r"k(A) = \|A\|\,\|A^{-1}\| \ge 1", r"\text{error in } X \le k \times \text{error in } B \quad(\text{round } k \text{ up})", r"k \approx 10^p:\ \text{about } p \text{ digits lost}"],
                 "To recap. ^The condition number is the norm of A, times the norm of the inverse. ^It multiplies the relative error, and in this bound we round it up. ^And it tells you how many digits you can lose.")
        self.luyen([r"A = " + mt("3 1; 1 2") + r",\quad B = " + cot(4, 3), r"|\Delta b_i| \le 0.03"], "Bound the relative error of X in the ∞-norm.", "Your turn. Compute k, and bound the relative error of X.")
