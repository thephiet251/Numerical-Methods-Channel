import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.4", ten="Cholesky factorization of a 3×3 matrix",
    bia=("Cholesky", "factorization", "half the work", "A = BB^T"),
    mo_ta="A symmetric positive definite matrix has its own shortcut: A = BBᵀ, with one triangular matrix instead of two. Compute B entry by entry, solve the system, and learn why you should keep square roots exact.",
    luyen="Solve AX = B by Cholesky with A = [4 2 2; 2 5 3; 2 3 6], B = (4, 0, 5).",
    dap_an="B = [2 0 0; 1 2 0; 1 1 2], Y = (2, −1, 2), X = (1, −1, 1).",
    the="cholesky factorization, symmetric positive definite, square root method, linear systems")

B = np.array([[2, 0, 0], [1, 3, 0], [-1, 2, 1]])
A = B @ B.T
assert (A == [[4, 2, -2], [2, 10, 5], [-2, 5, 6]]).all() and (A @ [2, -1, 1] == [4, -1, -3]).all()
_B = np.array([[2, 0, 0], [1, 2, 0], [1, 1, 2]])
assert (_B @ _B.T == [[4, 2, 2], [2, 5, 3], [2, 3, 6]]).all() and (_B @ _B.T @ [1, -1, 1] == [4, 0, 5]).all()


class Bai2_4(Bai):
    def construct(self):
        self.mo("Cholesky factorization", [he(r"4x_1 &+ 2x_2 &- 2x_3 &= 4", r"2x_1 &+ 10x_2 &+ 5x_3 &= -1", r"-2x_1 &+ 5x_2 &+ 6x_3 &= -3")],
                "Look at the numbers. The matrix is the same above and below the diagonal. For such a matrix, one triangular factor is enough, and the work is cut in half.")
        kw = dict(cot=1.0, hang=0.85, co=52, vach=0)
        ma = MaTran(A.tolist(), [-4.6, 1.2, 0], **kw)
        mb = MaTran([["?", 0, 0], ["?", "?", 0], ["?", "?", "?"]], [-0.2, 1.2, 0], **kw)
        mt_ = MaTran([["?", "?", "?"], [0, "?", "?"], [0, 0, "?"]], [4.2, 1.2, 0], **kw)
        dau = VGroup(MathTex("=", font_size=60).move_to([-2.45, 1.2, 0]), *[MathTex(t, font_size=44, color=NHAT).move_to([x, -0.6, 0]) for t, x in (("A", -4.6), ("B", -0.2), ("B^T", 4.2))])
        o = lambda i, j: [mb.doi(i, j, int(B[i, j]))] + ([mt_.doi(j, i, int(B[i, j]))])
        self.canh("We look for B, with zeros above the diagonal. The second factor is B, flipped. ^So every number that we find appears twice.", [FadeIn(ma), FadeIn(mb), FadeIn(mt_), FadeIn(dau)], None, td="One factor, used twice")
        self.bang(-6.3, 12.4, -1.3, 52, 0.28)
        self.canh("The first corner: ^its square is 4, so it is 2. ^Then divide the first column by 2. ^That gives 1, and −1.",
                  None, [(r"b_{11} = \sqrt4 = 2", CAM), *o(0, 0)], (r"b_{21} = \tfrac22 = 1,\qquad b_{31} = \tfrac{-2}{2} = -1", CAM), [*o(1, 0), *o(2, 0)], td="Column 1")
        self.canh("Second row. ^10 minus 1 squared is 9, and the root is 3. ^Then 5 minus −1, divided by 3, is 2.",
                  None, [(r"~b_{22} = \sqrt{10 - 1^2} = 3", CAM), *o(1, 1)], [(r"b_{32} = \frac{5 - (-1)(1)}{3} = 2", CAM), *o(2, 1)], td="Column 2")
        self.canh("Last corner. ^6 minus 1 minus 4 is 1. The root is 1. ^Every number under a root was positive, so the matrix is positive definite.",
                  None, [(r"~b_{33} = \sqrt{6 - (-1)^2 - 2^2} = 1", CAM), *o(2, 2)], (r"\text{all roots exist} \iff A \text{ is positive definite}", LUC), td="The last corner", nghi=0.8)
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Now solve, first down with B. ^2, then −1, then 1.", r"BY = \begin{bmatrix}4\\-1\\-3\end{bmatrix}", [r"y_1 = \tfrac42 = 2,\quad y_2 = \tfrac{-1-2}{3} = -1", (r"y_3 = -3 + 2 - 2(-1) = 1", LUC)], td="Solve: down, then up")
        self.canh("Then up, with B transposed. ^1, then −1, then 2.", r"~B^T X = Y", [r"x_3 = 1,\quad x_2 = \tfrac{-1-2}{3} = -1", (r"x_1 = \tfrac{2 + 1 + 1}{2} = 2", LUC)], nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Here the roots were nice. Usually they are not. ^Suppose that an entry is the root of 2, and you write 1.41. ^Later you square it, and get 1.9881, not 2. ^So 5 minus 2 becomes 3.0119. ^An error of one percent in the third digit has already moved into the next row.".replace("An error of one percent in the third digit has already moved into the next row.", "The error has already moved into the next row."),
                  None, r"b_{21} = \sqrt2 \approx 1.41", (r"1.41^2 = 1.9881 \ne 2", DO), (r"5 - 1.9881 = 3.0119 \quad\text{instead of } 3", DO), None, td="Rounding: keep the roots", nghi=0.8)
        self.canh("^So write the root of 2 as it is. When you square it, it disappears.", (r"b_{21} = \sqrt2 \;\Rightarrow\; b_{21}^2 = 2 \text{ exactly}", LUC), nghi=0.8)
        self.nho([r"b_{ii} = \sqrt{a_{ii} - \text{squares to the left}}", r"b_{ij} = \frac{a_{ij} - \text{row}\cdot\text{row}}{b_{jj}}", "#Keep square roots exact."],
                 "To recap. ^On the diagonal: subtract the squares to the left, and take the root. ^Below the diagonal: subtract, and divide. ^And keep the roots exact.")
        self.luyen([he(r"4x_1 &+ 2x_2 &+ 2x_3 &= 4", r"2x_1 &+ 5x_2 &+ 3x_3 &= 0", r"2x_1 &+ 3x_2 &+ 6x_3 &= 5")], "Find B, then solve the system.", "Your turn. Find B, and then solve the system.")
