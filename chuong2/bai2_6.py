import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.6", ten="Vector and matrix norms in one minute",
    bia=("Matrix norms", "made easy", "rows or columns?", r"\|A\|_1,\ \|A\|_\infty"),
    mo_ta="How big is a vector? How big is a matrix? Compute the 1-norm and the ∞-norm with simple sums, see what they mean in a picture, find the parameter that makes ‖T‖ < 1, and use norms to measure rounding errors.",
    luyen="T = [0.3 a 0.2; 0.1 0.4 a; 0.2 −0.5 0.1]. For which a is ‖T‖∞ < 1? And ‖T‖₁ < 1?",
    dap_an="Row sums: 0.5 + |a|, 0.5 + |a|, 0.8, so ‖T‖∞ < 1 when |a| < 0.5. Column sums: 0.6, 0.9 + |a|, 0.3 + |a|, so ‖T‖₁ < 1 when |a| < 0.1.",
    the="matrix norm, vector norm, infinity norm, one norm, row sum, column sum")

A = np.array([[1, -2, 3], [4, 0, -1], [-2, 5, 2]])
assert np.linalg.norm(A, 1) == 7 and np.linalg.norm(A, np.inf) == 9


class Bai2_6(Bai):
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

        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Soon we will need a matrix with norm below 1. ^For which a is that true? ^The row sums are 0.3 plus the size of a, 0.8, and again 0.3 plus the size of a. ^So the size of a must be below 0.7. ^By columns, we get 0.5 plus the size of a. Then it must be below 0.5.",
                  r"T = " + mt("0.2 a -0.1; 0.3 -0.1 0.4; a 0.2 0.1"), None, r"\text{rows: } 0.3+|a|,\;\; 0.8,\;\; 0.3+|a|", (r"\|T\|_\infty < 1 \iff |a| < 0.7", CAM), (r"\|T\|_1 < 1 \iff |a| < 0.5", XANH), td="Find the parameter", nghi=0.9)
        self.het_hinh()
        self.bang_rong()
        self.canh("Norms also measure rounding. ^Round every entry of a vector to three decimals. ^Each entry moves by at most 0.0005. ^In the infinity norm, the whole vector moves by at most 0.0005, however long it is. ^In the one norm, the errors add up: n times as much.",
                  None, None, r"|\Delta x_k| \le 0.0005", (r"\|\Delta X\|_\infty \le 0.0005", CAM), (r"\|\Delta X\|_1 \le n\times 0.0005", XANH), td="Rounding a whole vector", nghi=0.8)
        self.nho([r"\|A\|_\infty = \text{largest row sum}", r"\|A\|_1 = \text{largest column sum}", r"\text{rounding: } \|\Delta X\|_\infty \le \text{half a unit}"],
                 "To recap. ^Infinity: rows. ^One: columns. ^And in the infinity norm, rounding costs at most half a unit, for the whole vector.")
        self.luyen([r"T = " + mt("0.3 a 0.2; 0.1 0.4 a; 0.2 -0.5 0.1")], "For which a is the ∞-norm below 1? And the 1-norm?", "Your turn. For which a is each norm below one?")
