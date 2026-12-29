import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.3", ten="LU: one factorization, many right-hand sides",
    bia=("One LU,", "many systems", "factor only once", r"AX=B_1,\ AX=B_2"),
    mo_ta="Factor a matrix once and solve two systems with it. Count the work you save, find the parameter for which Doolittle fails, and see where to go next: LU with pivoting.",
    luyen="A = [1 2 1; 2 m 3; 1 3 4]. For which m does A = LU exist? Factor A for m = 5.",
    dap_an="u₂₂ = m − 4, so m ≠ 4. For m = 5: L = [1 0 0; 2 1 0; 1 1 1], U = [1 2 1; 0 1 1; 0 0 2].",
    the="LU factorization, multiple right hand sides, doolittle, zero pivot, operation count")

L = np.array([[1, 0, 0], [2, 1, 0], [-1, -3, 1]])
U = np.array([[4, -2, 1], [0, 1, 2], [0, 0, 3]])
A = L @ U
for b, x in (([8, 19, -11], [1, -1, 2]), ([-5, -10, 2], [0, 2, -1])):
    assert (A @ x == b).all()
assert (np.array([[1, 0, 0], [2, 1, 0], [1, 1, 1]]) @ np.array([[1, 2, 1], [0, 1, 1], [0, 0, 2]]) == np.array([[1, 2, 1], [2, 5, 3], [1, 3, 4]])).all()


class Bai2_3(Bai):
    def construct(self):
        self.mo("One matrix, two systems", [r"A = " + mt("4 -2 1; 8 -3 4; -4 -1 -4"), r"AX = \begin{bmatrix}8\\19\\-11\end{bmatrix},\qquad AX = \begin{bmatrix}-5\\-10\\2\end{bmatrix}"],
                "Often the matrix stays the same, and only the right side changes. New prices, new loads, new measurements. Do not start again each time.", co=56)
        self.bang_rong(co=50)
        self.canh("Factor once. ^First row of U, then the multipliers 2 and −1. ^Second row of U: 1 and 2, and the multiplier −3. ^The corner is 3.",
                  None, r"L = " + mt("1 0 0; 2 1 0; -1 ? 1") + r"\quad U = " + mt("4 -2 1; 0 ? ?; 0 0 ?"), r"L = " + mt("1 0 0; 2 1 0; -1 -3 1") + r"\quad U = " + mt("4 -2 1; 0 1 2; 0 0 ?"), r"~A = " + mt("1 0 0; 2 1 0; -1 -3 1") + mt("4 -2 1; 0 1 2; 0 0 3"), td="Factor once", nghi=0.8)
        self.canh("First right side. ^Down with L: 8, 3, 6. ^Up with U: 2, −1, 1.",
                  r"B_1 = " + cot(8, 19, -11), r"LY = B_1:\ Y = (8,\ 3,\ 6)", (r"UX = Y:\ X = (1,\ -1,\ 2)", LUC), td="First system")
        self.canh("Second right side. The factors are already there. ^Down: −5, 0, −3. ^Up: −1, 2, 0. ^Two short substitutions, and nothing else.",
                  r"~B_2 = " + cot(-5, -10, 2), r"LY = B_2:\ Y = (-5,\ 0,\ -3)", (r"UX = Y:\ X = (0,\ 2,\ -1)", LUC), None, td="Second system", nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("How much do you save? ^Factoring takes about two thirds of n cubed operations. ^A pair of substitutions takes two n squared. ^For a thousand unknowns, that is 667 million, against 2 million.",
                  None, r"\text{factor: } \tfrac23 n^3", r"\text{each new } B:\ 2n^2", (r"n = 1000:\quad 667\,000\,000 \;\text{ vs. }\; 2\,000\,000", LUC), td="The work", nghi=0.8)

        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("When does it fail? ^Take this matrix with a parameter m. ^The second pivot is m minus 2. ^We divide by it, so m must not be 2.",
                  None, r"A = " + mt("2 1 1; 4 m 3; 2 5 m"), r"u_{22} = m - 2,\qquad \ell_{32} = \frac{4}{m-2}", (r"m \ne 2", LUC), td="When does it fail?", nghi=0.7)
        assert (np.array([[1, 0, 0], [1, 1, 0], [2, 0, 1]]) @ np.array([[2, 1, 1], [0, 4, 1], [0, 0, 1]]) == np.array([[2, 1, 1], [2, 5, 2], [4, 2, 3]])).all()
        self.canh("Look at m equals 2. ^After the first column, the second pivot is zero. ^We cannot divide by it, so plain LU stops here, ^even though this matrix is invertible.",
                  None, r"~m = 2:\quad " + mt("2 1 1; 4 2 3; 2 5 2") + r"\;\to\; " + mt("2 1 1; 0 0 1; 0 4 1"), (r"u_{22} = 0 \;\Rightarrow\; \text{no } A = LU", DO), (r"\text{but } \det A = -8 \ne 0", CAM), td="When plain LU cannot be used", nghi=0.8)
        self.canh("A note for students. This course skips that case. ^If you meet it, look up LU with pivoting. ^The idea is to swap rows first. P is the matrix that swaps the rows, and then P times A has an LU factorization.",
                  None, (r"~\text{Look up: LU with pivoting}", XANH), (r"PA = LU \qquad (P \text{ swaps rows})", LUC), td="Note: this course skips that case", nghi=1)
        self.nho([r"\text{Factor } A \text{ once, reuse } L \text{ and } U", r"\text{No zero pivot: } u_{kk} \ne 0", r"\text{Zero pivot? Look up } PA = LU"],
                 "To recap. ^Factor once, and use L and U again. ^Doolittle needs pivots that are not zero. ^And if a pivot is zero, look up LU with pivoting.")
        self.luyen([r"A = " + mt("1 2 1; 2 m 3; 1 3 4")], "For which m does A = LU exist? Factor A for m = 5.", "Your turn. For which m does it work? And what are L and U, when m is 5?")
