import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.5", ten="Positive definite? Find the parameter",
    bia=("Positive", "definite?", "find the parameter", r"\begin{bmatrix}2&1&\alpha\\1&2&1\\\alpha&1&2\end{bmatrix}"),
    mo_ta="For which α is the matrix positive definite? Test the corner determinants, turn them into one inequality, and see how Cholesky answers the same question by itself. Then watch rounding turn a bad matrix into one that looks fine.",
    luyen="For which α is [1 α 0; α 4 1; 0 1 2] positive definite?",
    dap_an="Δ₂ = 4 − α² > 0 and Δ₃ = 7 − 2α² > 0. The second is stricter: |α| < √3.5 ≈ 1.8708, rounded down to 1.870.",
    the="positive definite matrix, sylvester criterion, leading principal minors, cholesky, parameter")


class Bai2_5(Bai):
    def construct(self):
        self.mo("Find the parameter", [r"A = " + mt(r"2 1 \alpha; 1 2 1; \alpha 1 2"), r"\text{For which } \alpha \text{ is } A \text{ positive definite?}"],
                "Cholesky works only for a positive definite matrix. So exams love this question: for which values of alpha is that true?", co=60)
        self.bang_rong(co=54)
        self.canh("Use Sylvester's test. ^Take the determinants that grow from the top left corner. ^All of them must be positive.",
                  None, r"\Delta_1 = a_{11},\quad \Delta_2 = \begin{vmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{vmatrix},\quad \Delta_3 = \det A", (r"\Delta_1 > 0,\quad \Delta_2 > 0,\quad \Delta_3 > 0", XANH), td="Sylvester's test")
        self.canh("The first one is 2. ^The second one is 4 minus 1, which is 3. ^Neither depends on alpha.", r"~\Delta_1 = 2 > 0", r"\Delta_2 = 2\cdot 2 - 1\cdot 1 = 3 > 0", None, td="Compute")
        self.canh("The third one does. ^Expand along the first row. ^Collect the terms, ^and factor. ^This is positive between the two roots: ^alpha is between −1 and 2.",
                  None, r"\Delta_3 = 2(4-1) - (2-\alpha) + \alpha(1-2\alpha)", r"= -2\alpha^2 + 2\alpha + 4", r"= -2(\alpha-2)(\alpha+1) > 0", None, (r"-1 < \alpha < 2", LUC), nghi=0.9)
        for a in (-1.01, -.99, 1.99, 2.01):
            m = np.array([[2, 1, a], [1, 2, 1], [a, 1, 2]])
            assert (np.linalg.eigvalsh(m).min() > 0) == (-1 < a < 2)

        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("For a matrix with plain numbers, you do not need the determinants. ^Just start Cholesky. ^2, then 3, ^and then the root of 5 minus 9. ^That does not exist. So this matrix is not positive definite.",
                  None, r"A = " + mt("4 6 2; 6 5 1; 2 1 3"), r"b_{11} = 2,\quad b_{21} = \tfrac62 = 3", (r"b_{22} = \sqrt{5 - 3^2} = \sqrt{-4}", DO), (r"\text{not positive definite}", DO), td="Cholesky tests it for you", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("Now a trap. ^This matrix has determinant zero, so it is not positive definite. ^Write it with four decimals, and run Cholesky. ^Under the root we get 0.00001. It is positive. ^The rounded matrix passes the test, and the real one does not.",
                  None, r"A = \begin{bmatrix}1 & \frac13\\[8pt] \frac13 & \frac19\end{bmatrix},\qquad \Delta_2 = \frac19 - \frac19 = 0", r"\begin{bmatrix}1 & 0.3333\\ 0.3333 & 0.1111\end{bmatrix}", (r"0.1111 - 0.3333^2 = 0.00001\ldots > 0", DO), None, td="Rounding: a sign you cannot trust", nghi=0.8)
        self.canh("^So when the number under a root is close to zero, do not trust its sign. Use fractions, or more digits.", (r"\approx 0 \;\Rightarrow\; \text{use fractions or more digits}", LUC), nghi=0.8)
        assert 0 < .1111 - .3333**2 < 2e-5
        self.nho([r"\Delta_1,\ \Delta_2,\ \Delta_3 > 0", r"\text{Cholesky: every number under a root } > 0", "#Close to zero, rounding can flip the sign."],
                 "To recap. ^With a parameter, use the corner determinants. ^With numbers, just run Cholesky. ^And near zero, rounding can change the sign.")
        self.luyen([mt(r"1 \alpha 0; \alpha 4 1; 0 1 2")], "For which α is it positive definite?", "Your turn. For which alpha is this matrix positive definite?")
