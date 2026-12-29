import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.2", ten="LU factorization (Doolittle), step by step",
    bia=("LU", "factorization", "Doolittle, 3×3", "A = LU"),
    mo_ta="Split a 3×3 matrix into a lower and an upper triangular matrix, one row of U and one column of L at a time. Read the diagonal of U from the corner determinants of A, solve the system with two easy substitutions, and check the residual. With a short hint on Crout's method.",
    luyen="Find A = LU for A = [2 1 −1; 4 5 −3; −2 5 3], and det A.",
    dap_an="L = [1 0 0; 2 1 0; −1 2 1], U = [2 1 −1; 0 3 −1; 0 0 4], det A = 2·3·4 = 24.",
    the="LU factorization, LU decomposition, doolittle, forward substitution, back substitution, linear systems")

A = np.array([[2, -1, 3], [6, -2, 7], [-4, 6, -9]])
L = np.array([[1, 0, 0], [3, 1, 0], [-2, 4, 1]])
U = np.array([[2, -1, 3], [0, 1, -2], [0, 0, 5]])
assert (L @ U == A).all()
assert (np.array([[1, 0, 0], [2, 1, 0], [-1, 2, 1]]) @ np.array([[2, 1, -1], [0, 3, -1], [0, 0, 4]]) == np.array([[2, 1, -1], [4, 5, -3], [-2, 5, 3]])).all()


class Bai2_2(Bai):
    def construct(self):
        self.mo("LU factorization", [he(r"2x_1 &- x_2 &+ 3x_3 &= -3", r"6x_1 &- 2x_2 &+ 7x_3 &= -5", r"-4x_1 &+ 6x_2 &- 9x_3 &= 17")],
                "Triangular systems are easy. So here is the idea: split the matrix into two triangular ones, and solve two easy systems instead of a hard one.")
        kw = dict(cot=1.0, hang=0.85, co=52, vach=0)
        ma = MaTran(A.tolist(), [-4.6, 1.2, 0], **kw)
        ml = MaTran([[1, 0, 0], ["?", 1, 0], ["?", "?", 1]], [-0.2, 1.2, 0], **kw)
        mu = MaTran([["?", "?", "?"], [0, "?", "?"], [0, 0, "?"]], [4.2, 1.2, 0], **kw)
        dau = VGroup(MathTex("=", font_size=60).move_to([-2.45, 1.2, 0]), *[MathTex(t, font_size=44, color=NHAT).move_to([x, -0.6, 0]) for t, x in (("A", -4.6), ("L", -0.2), ("U", 4.2))])
        self.canh("L has ones on the diagonal, and zeros above. U has zeros below. ^We fill in the rest, one line at a time.", [FadeIn(ma), FadeIn(ml), FadeIn(mu), FadeIn(dau)], None, td="The shape of L and U")
        self.bang(-6.3, 12.4, -1.3, 52, 0.28)
        self.canh("Start with the first row of U. ^It is just the first row of A.", None, [mu.doi(0, 0, 2), mu.doi(0, 1, -1), mu.doi(0, 2, 3)], td="Row 1 of U")
        self.canh("Then the first column of L. ^Divide the first column of A by 2. ^6 over 2 is 3, ^and −4 over 2 is −2.",
                  None, (r"\ell_{21} = \tfrac{6}{2} = 3,\qquad \ell_{31} = \tfrac{-4}{2} = -2", CAM), ml.doi(1, 0, 3), ml.doi(2, 0, -2), td="Column 1 of L")
        self.canh("Second row of U. ^Take the entry of A, and subtract row 2 of L times the column of U. ^−2 minus 3 times −1 is 1. ^7 minus 3 times 3 is −2.",
                  None, None, [(r"~u_{22} = -2 - 3(-1) = 1", CAM), mu.doi(1, 1, 1)], [(r"u_{23} = 7 - 3\cdot 3 = -2", CAM), mu.doi(1, 2, -2)], td="Row 2 of U")
        self.canh("Second column of L: ^the same subtraction, and then divide by {u₂₂|u two two}. ^That gives 4. ^And the last corner is 5.",
                  None, (r"~\ell_{32} = \frac{6 - (-2)(-1)}{1} = 4", CAM), ml.doi(2, 1, 4), [(r"u_{33} = -9 - (-2)(3) - 4(-2) = 5", CAM), mu.doi(2, 2, 5)], td="The last entries", nghi=0.8)

        # Đường chéo của U từ các định thức con chính
        D = [round(np.linalg.det(np.array(A, float)[:i, :i])) for i in (1, 2, 3)]
        assert D == [2, 2, 10] and [D[0], D[1] / D[0], D[2] / D[1]] == [2, 1, 5]
        self.het_hinh()
        self.bang_rong(co=50)
        goc = MaTran(A.tolist(), [4.2, 0.6, 0], **kw)
        o = [Rectangle(width=k - 0.08, height=0.85 * k - 0.06, color=m, stroke_width=4).move_to([2.7 + k / 2, 0.6 + 1.275 - 0.425 * k, 0]) for k, m in ((1, XANH), (2, DO), (3, LUC))]
        self.canh("There is a shortcut for the diagonal of U. ^Take the determinants of the top left corners of A. ^The 1 by 1 corner gives 2. ^The 2 by 2 corner gives 2 again. ^And the whole matrix gives 10.",
                  FadeIn(goc), [r"D_1 = 2", Create(o[0])], [r"D_2 = \begin{vmatrix} 2 & -1\\ 6 & -2\end{vmatrix} = 2", ReplacementTransform(o[0].copy(), o[1])], [r"D_3 = \det A = 10", ReplacementTransform(o[1].copy(), o[2])], td="The diagonal from determinants")
        self.canh("L has ones on its diagonal, so each corner determinant is the product of the first diagonal entries of U. ^So divide each one by the one before. ^2, ^then 2 over 2, which is 1, ^then 10 over 2, which is 5. ^The same diagonal as before. It also shows when this works: no corner determinant before the last may be zero.",
                  r"~D_k = u_{11}u_{22}\cdots u_{kk}", (r"u_{11} = D_1,\qquad u_{kk} = \frac{D_k}{D_{k-1}}", XANH), (r"u_{11} = 2", LUC), (r"u_{22} = \tfrac{2}{2} = 1", LUC), (r"u_{33} = \tfrac{10}{2} = 5", LUC), None, nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Now solve. First L Y equals B, from the top down. ^{y₁|y one} is −3. ^{y₂|y two} is −5 plus 9, which is 4. ^{y₃|y three} is 17 minus 6 minus 16, which is −5.",
                  r"LY = B:\quad " + mt("1 0 0; 3 1 0; -2 4 1") + "Y = " + cot(-3, -5, 17), r"y_1 = -3", r"y_2 = -5 - 3(-3) = 4", (r"y_3 = 17 + 2(-3) - 4\cdot 4 = -5", LUC), td="Forward: LY = B")
        self.canh("Then U X equals Y, from the bottom up. ^{x₃|x three} is −1. ^{x₂|x two} is 4 minus 2, which is 2. ^And {x₁|x one} is 1.",
                  r"~UX = Y:\quad " + mt("2 -1 3; 0 1 -2; 0 0 5") + "X = " + cot(-3, 4, -5), r"x_3 = \tfrac{-5}{5} = -1", r"x_2 = 4 + 2(-1) = 2", (r"x_1 = \tfrac{-3 + 2 - 3(-1)}{2} = 1", LUC), td="Back: UX = Y", nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("With decimals, L and U are rounded. How do you check? ^Put your X back into the system, and look at what is left over. ^This is the residual. ^Here it is exactly zero. ^With rounded numbers it should be tiny. If it is not, a step went wrong.",
                  None, None, r"R = B - AX", (r"R = " + cot(-3, -5, 17) + "-" + mt("2 -1 3; 6 -2 7; -4 6 -9") + cot(1, 2, -1) + "=" + cot(0, 0, 0), LUC), None, td="Rounding: check the residual", nghi=0.8)
        self.canh("Also keep every multiplier in full, or as a fraction. ^One rounded multiplier spoils its whole row.", None, (r"\tfrac{1}{3},\ \text{not } 0.33", CAM), nghi=0.8)
        # Gợi ý Crout, không giải
        self.het_hinh()
        ma = MaTran(A.tolist(), [-4.6, 1.2, 0], **kw)
        ml = MaTran([["?", 0, 0], ["?", "?", 0], ["?", "?", "?"]], [-0.2, 1.2, 0], **kw)
        mu = MaTran([[1, "?", "?"], [0, 1, "?"], [0, 0, 1]], [4.2, 1.2, 0], **kw)
        dau = VGroup(MathTex("=", font_size=60).move_to([-2.45, 1.2, 0]), *[MathTex(t, font_size=44, color=NHAT).move_to([x, -0.6, 0]) for t, x in (("A", -4.6), ("L", -0.2), ("U", 4.2))])
        self.bang(-6.3, 12.4, -1.3, 52, 0.28)
        self.canh("What we did is called Doolittle's method. ^The ones are on the diagonal of L, and we start with a row of U. ^Its twin is Crout's method. There, the ones are on the diagonal of U. ^So you start with the first column of L, then a row of U, and so on. ^The two easy systems stay the same. Try it on this matrix yourself.",
                  (r"\makebox[5.2em][l]{Doolittle:}\ \ell_{kk} = 1 \qquad \text{row of } U,\ \text{then column of } L", NHAT), [FadeIn(ma), FadeIn(ml), FadeIn(mu), FadeIn(dau)], (r"\makebox[5.2em][l]{Crout:}\ u_{kk} = 1 \qquad \text{column of } L,\ \text{then row of } U", CAM), None, td="A hint: Crout's method", nghi=0.9)
        self.nho([r"A = LU:\ \text{row of } U, \text{ column of } L, \ldots", r"LY = B \downarrow \qquad UX = Y \uparrow", r"\text{check: } B - AX \approx 0"],
                 "To recap. ^A row of U, then a column of L, and so on. ^Solve down with L, then up with U. ^And check the residual.")
        self.luyen([r"A = " + mt("2 1 -1; 4 5 -3; -2 5 3")], "Find L and U, then det A.", "Your turn. Find L and U, and then the determinant of A.")
