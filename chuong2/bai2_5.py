import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.5", ten="Vector and matrix norms: rows or columns?",
    bia=("Matrix norms", "made easy", "rows or columns?", r"\|A\|_1,\ \|A\|_\infty"),
    mo_ta="How big is a vector? How big is a matrix? Compute the 1-norm and the ∞-norm with simple sums, see what a matrix does to a vector and to its rounding error, learn why ‖A‖ is rounded up in a bound, and find the parameter that makes ‖T‖ < 1.",
    luyen="T = [0.3 a 0.2; 0.1 0.4 a; 0.2 −0.5 0.1]. For which a is ‖T‖∞ < 1? And ‖T‖₁ < 1?",
    dap_an="Row sums: 0.5 + |a|, 0.5 + |a|, 0.8, so ‖T‖∞ < 1 when |a| < 0.5. Column sums: 0.6, 0.9 + |a|, 0.3 + |a|, so ‖T‖₁ < 1 when |a| < 0.1.",
    the="matrix norm, vector norm, infinity norm, one norm, row sum, column sum")

A = np.array([[1, -2, 3], [4, 0, -1], [-2, 5, 2]])
assert np.linalg.norm(A, 1) == 7 and np.linalg.norm(A, np.inf) == 9


class Bai2_5(Bai):
    def construct(self):
        self.mo("How big is a matrix?", [r"X = \begin{bmatrix}2\\-3\\1\end{bmatrix},\qquad A = " + mt("1 -2 3; 4 0 -1; -2 5 2")],
                "To say that an error is small, we need one number that measures a whole vector, or a whole matrix. That number is called a norm.")
        self.bang_rong(co=54)
        self.canh("For a vector, there are two easy norms. ^The one norm adds the sizes of all entries: 6. ^The infinity norm takes only the largest one: 3.",
                  r"X = (2,\,-3,\,1)", (r"\|X\|_1 = |2| + |{-3}| + |1| = 6", XANH), (r"\|X\|_\infty = \max(2,\,3,\,1) = 3", CAM), td="Vectors")
        self.het_hinh()
        m = MaTran(A.tolist(), [-3.6, 0.6, 0], cot=1.25, hang=1.0, co=60, vach=0)
        hs = VGroup(*[MathTex(t, font_size=46, color=CAM).move_to([-0.7, m.cho(i, 0)[1], 0]) for i, t in enumerate(("6", "5", "9"))])
        cs = VGroup(*[MathTex(t, font_size=46, color=XANH).move_to([m.cho(0, j)[0], -1.55, 0]) for j, t in enumerate(("7", "7", "6"))])
        self.bang(0.5, 6.2, 1.6, 50, 0.5)
        self.canh("For a matrix, add the sizes, too. ^Along the rows: 6, 5 and 9. ^The largest row sum is the infinity norm: 9. ^Down the columns: 7, 7 and 6. ^The largest column sum is the one norm: 7.",
                  FadeIn(m), FadeIn(hs), (r"\|A\|_\infty = 9 \quad\text{(rows)}", CAM), FadeIn(cs), (r"\|A\|_1 = 7 \quad\text{(columns)}", XANH), td="Matrices: add and take the largest")
        self.canh("A small trick to remember it. ^The 1 stands upright, like a column. ^The infinity sign lies flat, like a row.", None, r"1 \;|\; \text{column}", r"\infty \;-\; \text{row}", nghi=0.8)

        self.het_hinh()
        self.bang()
        P = Phang(goc=(3.7, -0.4), u=0.42, x=(-7, 7), y=(-7.4, 7))
        M = np.array([[1, 2], [3, 4]])
        g = lambda q, mau: Polygon(*[P.p(*v) for v in q], color=mau, stroke_width=4, fill_color=mau, fill_opacity=0.18)
        vuong = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
        self.canh("What does it mean? ^Take all vectors of size at most 1. In the infinity norm, they fill a square. ^The matrix stretches it into this thin shape. ^The largest coordinate that appears is 7. That is exactly the norm. ^So a norm is the largest stretch.",
                  None, [r"A = " + mt("1 2; 3 4"), FadeIn(P.hinh), FadeIn(g(vuong, XANH))], FadeIn(g([tuple(M @ v) for v in vuong], CAM)), [(r"\|A\|_\infty = 3 + 4 = 7", CAM), FadeIn(DashedLine(P.p(-1, 7), P.p(5, 7), color=DO, stroke_width=3))], (r"\|AX\| \le \|A\|\,\|X\|", LUC), td="The largest stretch", nghi=0.8)

        # Ý nghĩa của A: máy nhân, và nó làm gì với sai số
        v, w = np.array([1, 1]), np.array([1, -1])
        assert (M @ v == [3, 7]).all() and (M @ w == [-1, -1]).all()
        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("So think of the matrix A as a machine. ^X goes in, and A times X comes out. ^Put in 1, 1. Out comes 3, 7. The size went from 1 to 7. ^Put in 1, −1. The size stays 1. ^So the norm of A is the worst case: the output is at most 7 times as big as the input.",
                  None, r"X \;\longrightarrow\; \fbox{$A$} \;\longrightarrow\; AX \qquad A = " + mt("1 2; 3 4"), (r"X = (1,\,1): \quad AX = (3,\,7), \quad\text{size } 1 \to 7", CAM), r"X = (1,\,{-1}): \quad AX = (-1,\,{-1}), \quad\text{size } 1 \to 1", (r"\|AX\|_\infty \le 7\,\|X\|_\infty", LUC), td="What A does to a vector", nghi=0.8)

        # Làm tròn: từng phần tử, rồi qua A
        x = np.array([2 / 3, 1 / 7]); xt = np.round(x, 3); dx = np.abs(xt - x); dy = np.abs(M @ (xt - x))
        assert (xt == [.667, .143]).all() and dx.max() <= .0005 and .00033 < dx[0] < .00034 and .00014 < dx[1] < .00015 and .00157 < dy.max() < .0016 <= 7 * .0005
        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("Now round the input. ^Say that X is two thirds and one seventh. Round each entry to three decimals. ^Each entry moves by at most half a unit in the last place, 0.0005. ^The infinity norm takes the largest move, so the whole vector also moves by at most 0.0005.",
                  None, r"X = \left(\tfrac23,\ \tfrac17\right) \;\to\; (0.667,\ 0.143)", r"|\Delta x_1| \approx 0.00033,\quad |\Delta x_2| \approx 0.00014 \quad(\text{each} \le 0.0005)", (r"\|\Delta X\|_\infty \le 0.0005", CAM), td="Round every entry", nghi=0.7)
        self.canh("Then A works on this error as well. ^It can grow, but at most 7 times. That is 0.0035. ^The true error here is 0.0016, safely inside.",
                  None, (r"\|A\,\Delta X\|_\infty \le 7\times 0.0005 = 0.0035", DO), (r"\text{true error} \approx 0.0016", LUC), nghi=0.9)

        # Chuẩn của A phải làm tròn lên
        C = np.array([[1, 1 / 3], [1 / 3, 1]]); e = np.abs(C @ [.0005, .0005]).max()
        assert abs(np.linalg.norm(C, np.inf) - 4 / 3) < 1e-12 and .000665 == round(1.33 * .0005, 9) < e < round(1.34 * .0005, 9) == .00067 and .000666 < e < .000667
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("What if the norm itself has to be rounded? ^Here the norm is four thirds, 1.3333 and so on. ^The error of X can be 0.0005 in both entries. Then the error of A X is 0.000667.",
                  None, r"A = \begin{bmatrix}1 & \frac13\\[6pt] \frac13 & 1\end{bmatrix},\qquad \|A\|_\infty = \tfrac43 = 1.3333\ldots", r"\Delta X = (0.0005,\ 0.0005) \;\Rightarrow\; \|A\,\Delta X\|_\infty = 0.000666\ldots", td="Round the norm of A up", nghi=0.7)
        self.canh("^Round the norm to 1.33, as usual, and the bound is 0.000665. That is too small. The true error is bigger than the bound. ^Round it up to 1.34, and the bound is 0.00067. Now it is safe. ^So in an error bound, always round the norm of A up.",
                  (r"1.33 \times 0.0005 = 0.000665 \;<\; 0.000666\ldots \quad\text{wrong}", DO), (r"1.34 \times 0.0005 = 0.000670 \;>\; 0.000666\ldots \quad\text{safe}", LUC), (r"\text{In a bound: round } \|A\| \text{ up } \uparrow", CAM), nghi=1)

        # Vì sao muốn chuẩn nhỏ hơn 1
        self.het_hinh()
        self.bang_rong(co=54)
        assert .1 < .8**10 < .11
        self.canh("A norm of 7 can make errors bigger. When is an error sure to shrink? ^When the norm is below 1. ^For example, with norm 0.8, each multiplication leaves at most 80 percent of the error. ^After ten times, only 11 percent is left. ^The iterations in the next lessons need exactly this.",
                  None, (r"\|T\| < 1 \;\Rightarrow\; \text{errors shrink every time}", LUC), r"\|T\| = 0.8: \quad \text{error} \times 0.8 \text{ each time}", r"\text{after 10 times: } 0.8^{10} \approx 0.11", None, td="Why we want a norm below 1", nghi=0.8)

        # Câu hỏi có tham số
        self.het_hinh()
        self.bang(-6.3, 7.6, 2.2, 48, 0.4)
        ta = MathTex("T = " + mt("0.2 a -0.1; 0.3 -0.1 0.4; a 0.2 0.1"), font_size=42).move_to([6.5, 1.2, 0], aligned_edge=RIGHT)
        for z in (-.69, .69, -.71, .71, .49, .51):
            T_ = np.abs([[.2, z, -.1], [.3, -.1, .4], [z, .2, .1]])
            assert (T_.sum(1).max() < 1) == (abs(z) < .7) and (T_.sum(0).max() < 1) == (abs(z) < .5)
        self.canh("So here is the question. ^This matrix T has an unknown number a in it, in two places. ^Find all values of a that make the norm of T less than 1. ^We do it twice: with the infinity norm, and with the one norm.",
                  None, FadeIn(ta), (r"\text{Find all } a \text{ such that } \|T\| < 1:", XANH), [r"\text{1. with } \|T\|_\infty \text{ (rows)}", r"\text{2. with } \|T\|_1 \text{ (columns)}"], td="The question", nghi=0.8)
        self.canh("First the rows. ^Row 1: 0.2, plus the size of a, plus 0.1. ^Row 2 has no a: 0.8, already below 1. ^Row 3 is like row 1. ^So 0.3 plus the size of a must be below 1. The size of a is below 0.7.",
                  None, r"~\text{row 1: } 0.2 + |a| + 0.1 = 0.3 + |a|", r"\text{row 2: } 0.3 + 0.1 + 0.4 = 0.8 < 1", r"\text{row 3: } |a| + 0.2 + 0.1 = 0.3 + |a|", (r"0.3 + |a| < 1 \iff |a| < 0.7", CAM), td="1. Rows", nghi=0.8)
        self.canh("Now the columns. ^Column 1 gives 0.5 plus the size of a. ^Column 2, 0.3 plus the size of a. ^Column 3, 0.6. ^The first one is the strictest. So the size of a is below 0.5.",
                  None, r"~\text{col 1: } 0.2 + 0.3 + |a| = 0.5 + |a|", r"\text{col 2: } |a| + 0.1 + 0.2 = 0.3 + |a|", r"\text{col 3: } 0.1 + 0.4 + 0.1 = 0.6 < 1", (r"0.5 + |a| < 1 \iff |a| < 0.5", CAM), td="2. Columns", nghi=0.9)
        self.nho([r"\|A\|_\infty = \text{largest row sum},\quad \|A\|_1 = \text{largest column sum}", r"\|A\,\Delta X\| \le \|A\|\,\|\Delta X\| \quad (\text{round } \|A\| \text{ up})", r"\|T\| < 1 \;\Rightarrow\; \text{errors shrink}"],
                 "To recap. ^Infinity: rows. One: columns. ^A matrix makes an error at most as many times bigger as its norm, and in this bound the norm is rounded up. ^And with a norm below 1, errors shrink.")
        self.luyen([r"T = " + mt("0.3 a 0.2; 0.1 0.4 a; 0.2 -0.5 0.1")], "For which a is the ∞-norm below 1? And the 1-norm?", "Your turn. For which a is each norm below one?")
