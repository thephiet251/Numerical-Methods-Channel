import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.4", ten="Cholesky factorization of a 3×3 matrix",
    bia=("Cholesky", "factorization", "half the work", "A = BB^T"),
    mo_ta="A symmetric positive definite matrix has its own shortcut: A = BBᵀ, with one triangular matrix instead of two. Compute B entry by entry, check when B exists, see why we take the positive roots, read det A from the diagonal, and solve the system.",
    luyen="Solve AX = B by Cholesky with A = [4 2 2; 2 5 3; 2 3 6], B = (4, 0, 5). What is det A?",
    dap_an="B = [2 0 0; 1 2 0; 1 1 2], Y = (2, −1, 2), X = (1, −1, 1), det A = (2·2·2)² = 64.",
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
        self.canh("Last corner. ^6 minus 1 minus 4 is 1. The root is 1. So B is complete.",
                  None, [(r"~b_{33} = \sqrt{6 - (-1)^2 - 2^2} = 1", CAM), *o(2, 2)], td="The last corner", nghi=0.8)
        # Điều kiện tồn tại
        D = [round(np.linalg.det(A[:i, :i].astype(float))) for i in (1, 2, 3)]
        assert D == [4, 36, 36] and [np.prod(np.diag(B)[:i]) ** 2 for i in (1, 2, 3)] == D
        self.het_hinh()
        self.bang(-6.3, 8.2, 2.2, 52, 0.34)
        goc = MaTran(A.tolist(), [4.2, 0.9, 0], **kw)
        o3 = [Rectangle(width=i - 0.08, height=0.85 * i - 0.06, color=m, stroke_width=4).move_to([2.7 + i / 2, 0.9 + 1.275 - 0.425 * i, 0]) for i, m in ((1, XANH), (2, DO), (3, LUC))]
        self.canh("Does B always exist? No. A must pass two tests. ^First, A is symmetric. ^Second, A is positive definite. That means that every top left corner determinant is positive. ^Here they are 4, ^36, ^and 36. All positive, so B exists.",
                  [r"A = A^T", FadeIn(goc)], r"D_1 > 0,\;\; D_2 > 0,\;\; D_3 > 0", [r"D_1 = 4", Create(o3[0])], [r"D_2 = 4\cdot 10 - 2\cdot 2 = 36", ReplacementTransform(o3[0].copy(), o3[1])], [(r"D_3 = \det A = 36 \;\Rightarrow\; B \text{ exists}", LUC), ReplacementTransform(o3[1].copy(), o3[2])], td="When does B exist?", nghi=0.8)
        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("Here is one that fails. ^It is symmetric, but the second determinant is 1 minus 4, which is −3. ^So the second root is the root of −3. There is no real B.",
                  r"A = " + mt("1 2; 2 1"), r"D_1 = 1,\qquad D_2 = 1 - 4 = -3 < 0", (r"b_{22} = \sqrt{1 - 2^2} = \sqrt{-3} \quad\text{no real } B", DO), td="When it fails", nghi=0.8)

        # Thói quen chọn căn dương
        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("Now, which root do we take? ^The first square is 4, so the root can be 2 or −2. ^If you take −2, the whole first column of B changes sign, ^and B times B transposed is still A. ^So the habit is simple: always take the positive root. Then there is exactly one B, and everyone gets the same answer.",
                  r"b_{11}^2 = 4 \;\Rightarrow\; b_{11} = 2 \;\text{ or }\; {-2}", r"B = " + mt("2 0 0; 1 3 0; -1 2 1") + r"\quad\text{or}\quad " + mt("-2 0 0; -1 3 0; 1 2 1"), r"BB^T = A \;\text{ both times}", (r"\text{Habit: } b_{ii} > 0 \;\Rightarrow\; \text{only one } B", LUC), td="Take the positive root", nghi=0.9)
        assert (np.array([[-2, 0, 0], [-1, 3, 0], [1, 2, 1]]) @ np.array([[-2, 0, 0], [-1, 3, 0], [1, 2, 1]]).T == A).all()

        # Đường chéo và det A
        self.het_hinh()
        self.bang_rong(co=56)
        self.canh("The diagonal of B also gives the determinant of A. ^The determinant of B is the product of its diagonal, and B transposed has the same one. ^So the determinant of A is that product, squared. ^2 times 3 times 1 is 6, and 6 squared is 36. ^The same is true for each corner. So divide each corner determinant by the one before, take the root, and you get the diagonal of B.",
                  r"\det A = \det B \cdot \det B^T", (r"\det A = (b_{11}\,b_{22}\,b_{33})^2", XANH), (r"\det A = (2\cdot 3\cdot 1)^2 = 36", LUC), (r"b_{kk} = \sqrt{\frac{D_k}{D_{k-1}}}:\quad b_{22} = \sqrt{\tfrac{36}{4}} = 3,\quad b_{33} = \sqrt{\tfrac{36}{36}} = 1", CAM), td="The diagonal and det A", nghi=0.9)

        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Now solve, first down with B. ^2, then −1, then 1.", r"BY = \begin{bmatrix}4\\-1\\-3\end{bmatrix}", [r"y_1 = \tfrac42 = 2,\quad y_2 = \tfrac{-1-2}{3} = -1", (r"y_3 = -3 + 2 - 2(-1) = 1", LUC)], td="Solve: down, then up")
        self.canh("Then up, with B transposed. ^1, then −1, then 2.", r"~B^T X = Y", [r"x_3 = 1,\quad x_2 = \tfrac{-1-2}{3} = -1", (r"x_1 = \tfrac{2 + 1 + 1}{2} = 2", LUC)], nghi=0.8)

        self.nho([r"b_{ii} = \sqrt{a_{ii} - \text{squares to the left}} \;>\; 0", r"b_{ij} = \frac{a_{ij} - \text{row}\cdot\text{row}}{b_{jj}}", r"B \text{ exists} \iff A = A^T,\ \text{all } D_k > 0", r"\det A = (b_{11}b_{22}\cdots b_{nn})^2"],
                 "To recap. ^On the diagonal: subtract the squares to the left, and take the positive root. ^Below the diagonal: subtract, and divide. ^B exists when A is symmetric, and all corner determinants are positive. ^And the determinant of A is the product of the diagonal, squared.")
        self.luyen([he(r"4x_1 &+ 2x_2 &+ 2x_3 &= 4", r"2x_1 &+ 5x_2 &+ 3x_3 &= 0", r"2x_1 &+ 3x_2 &+ 6x_3 &= 5")], "Find B and det A, then solve the system.", "Your turn. Find B, and the determinant of A, and then solve the system.")
