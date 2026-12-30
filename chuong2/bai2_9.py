import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.9", ten="Gauss–Seidel: use the new values right away",
    bia=("Gauss–Seidel", "beats Jacobi", "use new values at once", r"x_2^{\text{new}} \leftarrow x_1^{\text{new}}"),
    mo_ta="Gauss–Seidel changes one small thing in Jacobi's method: use each new value as soon as you have it. Find the matrix T, its ∞-norm and 1-norm, and use the a priori and a posteriori error estimates. The same system now needs 4 steps instead of 6, and fewer key presses on a pocket calculator.",
    luyen="8x₁ + x₂ − x₃ = 8, x₁ − 7x₂ + 2x₃ = −4, 2x₁ + x₂ + 9x₃ = 12. From zero, compute X⁽²⁾ by Gauss–Seidel.",
    dap_an="X⁽¹⁾ = (1, 0.714286, 1.031746), X⁽²⁾ = (1.039683, 1.014739, 0.989544). The exact solution is (1, 1, 1).",
    the="gauss seidel, infinity norm, one norm, a priori error, a posteriori error, jacobi method, iterative methods, convergence speed, linear systems")


def gs(A, B, n):
    x, X = np.zeros(len(B)), [np.zeros(len(B))]
    for _ in range(n):
        for i in range(len(B)):
            x[i] = (B[i] - A[i] @ x + A[i, i] * x[i]) / A[i, i]
        X.append(x.copy())
    return X


A, B = np.array([[10, -1, 2], [-1, 11, -1], [2, -1, 10.0]]), np.array([6, 22, -10.0])
X = gs(A, B, 4)
S = lambda m: 3 / 7 * abs(X[m] - X[m - 1]).max()
S1 = lambda m: 0.32 / 0.68 * abs(X[m] - X[m - 1]).sum()
assert S(3) > 1e-3 > S(4) and S1(3) > 1e-3 > S1(4)
# T = (D - L)^-1 U và C = (D - L)^-1 B, viết A = D - L - U
T = np.linalg.solve(np.tril(A), np.tril(A) - A)
assert np.allclose(1100 * T, [[0, 110, -220], [0, 10, 80], [0, -21, 52]]) and np.allclose(np.linalg.solve(np.tril(A), B), X[1])
assert np.allclose(abs(T).sum(1), [0.3, 90 / 1100, 73 / 1100]) and np.allclose(abs(T).sum(0), [0, 141 / 1100, 0.32])
SB = lambda q, d: np.log(1e-3 * (1 - q) / d) / np.log(q)
assert 2.054 < abs(X[1]).max() <= 2.055 and 3.569 < abs(X[1]).sum() <= 3.570 and 6.63 < SB(0.3, 2.055) < 6.64 and 7.51 < SB(0.32, 3.57) < 7.52
_a, _b = np.array([[8, 1, -1], [1, -7, 2], [2, 1, 9.0]]), np.array([8, -4, 12.0])
_y, _e = gs(_a, _b, 2), np.linalg.solve(_a, _b)
print("BT 2.9", _y[1:], _e)


class Bai2_9(Bai):
    def construct(self):
        self.mo("Gauss–Seidel", [he("10x_1 & - x_2 & + 2x_3 & = 6", "-x_1 & + 11x_2 & - x_3 & = 22", "2x_1 & - x_2 & + 10x_3 & = -10"), r"\text{error} \le 10^{-3}"],
                "Jacobi solved this system in six steps. Change one small thing, and four steps are enough.")
        self.bang(-6.3, 6.0, 2.2, 50, 0.45)
        self.canh("In Jacobi's method, every new value uses only old values. ^But when you compute {x₂|x two}, the new {x₁|x one} is already there. ^So use it. ^And for {x₃|x three}, use both new values.",
                  None, None, [r"x_1 = \tfrac{1}{10}(6 + x_2 - 2x_3)", r"x_2 = \tfrac{1}{11}(22 + \boxed{x_1} + x_3)"], r"x_3 = \tfrac{1}{10}(-10 - 2\boxed{x_1} + \boxed{x_2})", td="Use new values at once")
        self.bang(0.15, 6.2, 2.2, 50, 0.45)
        cu, self.dong = self.dong, []
        self.canh("Do the first step by hand. ^{x₁|x one} is 0.6, as before. ^{x₂|x two} is 22.6 over 11, not 22 over 11. ^And {x₃|x three} is −0.9145.",
                  None, r"x_1 = \tfrac{6}{10} = 0.6", r"x_2 = \tfrac{22 + 0.6}{11} = 2.054545", r"x_3 = \tfrac{-10 - 1.2 + 2.054545}{10} = -0.914545", nghi=0.8)
        self.dong += cu

        # Ma trận lặp và hai chuẩn
        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("As a matrix formula, it is again T times the old X, plus C. ^Split A into its diagonal D, and the parts below and above it. ^Bring the new values to one side. That gives T and C. ^For our system, T looks like this. ^Its first column is zero, because the old {x₁|x one} is never used. ^And C is the first step from zero.",
                  (r"X^{(m)} = T\,X^{(m-1)} + C", XANH), r"A = D - L - U", (r"T = (D-L)^{-1}U,\qquad C = (D-L)^{-1}B", CAM), r"T = \frac{1}{1100}" + mt("0 110 -220; 0 10 80; 0 -21 52"), None, r"C = (0.6,\ 2.054545,\ -0.914545)", td="The matrix T", nghi=0.8)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("Now the two norms of T. ^By rows, the infinity norm is 330 over 1100: 0.3. ^By columns, the one norm is 352 over 1100: 0.32. ^Both are below 1, so Gauss–Seidel converges from any starting point.",
                  None, (r"\text{rows: } \|T\|_\infty = \tfrac{1}{1100}\max(330,\ 90,\ 73) = 0.3", CAM), (r"\text{columns: } \|T\|_1 = \tfrac{1}{1100}\max(0,\ 141,\ 352) = 0.32", XANH), (r"q < 1 \;\Rightarrow\; \text{converges from any } X^{(0)}", LUC), td="Two norms of T", nghi=0.8)

        # Hai công thức sai số
        self.play(*self.xoa(), run_time=0.4)
        self.canh("The two error estimates are the same as for Jacobi. ^A priori: from the first step, before you start. ^A posteriori: from the last change, after every step. ^Again, use the same norm everywhere.",
                  None, (r"\text{a priori: } \|X^{(m)} - \bar X\| \le \frac{q^m}{1-q}\,\|X^{(1)} - X^{(0)}\|", XANH), (r"\text{a posteriori: } \|X^{(m)} - \bar X\| \le \frac{q}{1-q}\,\|X^{(m)} - X^{(m-1)}\|", CAM), (r"\text{same norm for } T \text{ and for the vectors}", MUC), td="Two error estimates", nghi=0.8)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("First, the a priori estimate. ^In the infinity norm, the first step has size 2.0545 and so on. Round it up: 2.055. ^So m is at least 6.64. That is 7 steps. ^In the one norm, the first step has size 3.57, rounded up. ^Now m is at least 7.52. That is 8 steps.",
                  None, r"\|\cdot\|_\infty:\quad \|X^{(1)} - X^{(0)}\|_\infty \le 2.055", (r"\frac{0.3^m}{0.7}\cdot 2.055 \le 10^{-3} \;\Rightarrow\; m \ge 6.64 \;\Rightarrow\; m = 7", CAM), r"\|\cdot\|_1:\quad \|X^{(1)} - X^{(0)}\|_1 \le 3.57", (r"\frac{0.32^m}{0.68}\cdot 3.57 \le 10^{-3} \;\Rightarrow\; m \ge 7.52 \;\Rightarrow\; m = 8", XANH), td="A priori: how many steps?", nghi=0.9)

        # Bấm máy: lệnh và giá trị xếp theo cột
        self.het_hinh()
        hang = lambda y, a, b, mau: VGroup(*[MathTex(t, font_size=50, color=mau).move_to([x, y, 0], aligned_edge=LEFT) for t, x in ((a, -6.1), (b, 1.6))])
        self.canh("The pocket calculator likes this method. Type three commands in one line, separated by colons. ^A is the new {x₁|x one}. ^B is the new {x₂|x two}. It already uses the new A. ^C is the new {x₃|x three}. It uses the new A and B. ^No extra letters are needed, because each new value simply replaces the old one.",
                  FadeIn(hang(2.1, r"A = (6 + B - 2C) \div 10\;:", r"\text{new } x_1", XANH)), FadeIn(hang(1.15, r"B = (22 + A + C) \div 11\;:", r"\text{new } x_2", XANH)), FadeIn(hang(0.2, r"C = (-10 - 2A + B) \div 10", r"\text{new } x_3", XANH)),
                  FadeIn(hang(-1.0, r"\text{Jacobi needed } X,\ Y", r"\text{here: only } A,\ B,\ C", CAM)), td="Calculator: type one line", nghi=0.8)
        self.het_hinh()
        so = lambda v: f"{v:.6f}".rstrip("0").rstrip(".")
        k1 = MathTex(r"\boxed{\text{CALC}}\qquad B?\;\;0\;\boxed{=}\qquad C?\;\;0\;\boxed{=}", font_size=52).move_to([-6.1, 2.25, 0], aligned_edge=LEFT)
        t = self.bang_so(["m", "A = x_1", "B = x_2", "C = x_3"], [[str(m), (so(X[m][0]), XANH), (so(X[m][1]), XANH), (so(X[m][2]), XANH)] for m in (1, 2, 3)] + [[r"\vdots"] * 4], (1.2, 3.4, 3.4, 3.6), x=-6.1, y=1.1, co=52, cao=0.82)
        for c in (1, 2, 3):
            for h in t[1:3]:
                h[c].align_to(t[3][c], LEFT)
        self.canh("Press CALC, ^and enter zero for B and C. If it asks for A, just press equals. ^Now press equals, and read the values: 0.6, ^2.054545, ^and −0.914545. ^One step is only three presses. ^Keep pressing equals.",
                  FadeIn(k1[0][:8]), FadeIn(k1[0][8:]), [FadeIn(t[0]), FadeIn(t[1][0]), FadeIn(t[1][1])], FadeIn(t[1][2]), FadeIn(t[1][3]), FadeIn(MathTex(r"\text{one step: } 3 \times \boxed{=}", font_size=50, color=CAM).move_to([-6.1, -3.0, 0], aligned_edge=LEFT)), [FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4])], td="Press CALC, then = = =", nghi=0.9)

        # A posteriori với cả hai chuẩn
        self.het_hinh()
        tren = lambda v: f"{np.ceil(v * 1e6) / 1e6:.6f}"
        rows = [["0", "0", "0", "0", "", ""]] + [[str(m), *(f"{v:.6f}" for v in X[m]), (tren(S(m)), LUC if m == 4 else MUC), (tren(S1(m)), LUC if m == 4 else MUC)] for m in range(1, 5)]
        t = self.bang_so(["m", "x_1", "x_2", "x_3", (r"\tfrac{0.3}{0.7}\|\Delta X\|_\infty", CAM), (r"\tfrac{0.32}{0.68}\|\Delta X\|_1", XANH)], rows, (0.8, 2.1, 2.1, 2.3, 2.6, 2.6), x=-6.25, co=42, cao=0.85)
        self.canh("Now the a posteriori estimates, one for each norm. ^Start from zero. ^After step 3, both are still above 0.001. ^After step 4, both are below. Stop.",
                  None, [FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2])], [FadeIn(t[3]), FadeIn(t[4])], FadeIn(t[5]), td="A posteriori: when to stop", nghi=0.8)
        dap = "(" + r",\ ".join(f"{v:.4f}" for v in X[4]) + ")"
        self.canh("^This is our answer, after 4 steps, not 7 or 8.", FadeIn(MathTex(r"X^{(4)} \approx " + dap, font_size=50, color=LUC).move_to([0, -3.2, 0])), nghi=1)

        # So sánh
        self.het_hinh()
        t = self.bang_so(["", r"\text{Jacobi}", r"\text{Gauss--Seidel}"], [[r"\|T\|_\infty,\ \|T\|_1", r"0.3,\ 0.291", r"0.3,\ 0.32"], [r"\text{a priori } (\infty)", r"7 \text{ steps}", r"7 \text{ steps}"], [r"\text{a posteriori } (\infty)", r"6 \text{ steps}", (r"4 \text{ steps}", LUC)], [r"\text{true error}", r"2.9\times 10^{-4}", (r"2.6\times 10^{-5}", LUC)], [r"\text{calculator}", r"5 \times \boxed{=}", (r"3 \times \boxed{=}", LUC)]], (4, 3.6, 3.8), x=-5.7, co=48, cao=0.86)
        self.canh("Compare the two methods. ^Their norms are almost the same, ^so the a priori estimates look alike. ^But the a posteriori estimate sees the real speed: 4 steps instead of 6. ^And the true error is about ten times smaller. ^Each step also needs fewer key presses. ^Usually Gauss–Seidel wins. But not always: there are systems where only one of the two converges.",
                  [FadeIn(t[0]), FadeIn(t[1])], FadeIn(t[2]), FadeIn(t[3]), FadeIn(t[4]), FadeIn(t[5]), None, td="Jacobi or Gauss–Seidel?", nghi=0.8)
        assert 2.5e-5 < abs(X[4] - [1, 2, -1]).max() <= 2.6e-5
        self.nho(["#Use every new value at once.", r"T = (D-L)^{-1}U,\qquad q = \|T\|_\infty \text{ or } \|T\|_1", r"\text{a priori: } \frac{q^m}{1-q}\,\|X^{(1)} - X^{(0)}\|", r"\text{a posteriori: } \frac{q}{1-q}\,\|X^{(m)} - X^{(m-1)}\|"],
                 "To recap. ^Use each new value at once. ^Find T, and its norm q, by rows or by columns. ^The a priori estimate gives the number of steps before you start. ^The a posteriori estimate tells you when to stop.")
        self.luyen([he("8x_1 & + x_2 & - x_3 & = 8", "x_1 & - 7x_2 & + 2x_3 & = -4", "2x_1 & + x_2 & + 9x_3 & = 12")], "From zero, compute two Gauss–Seidel steps.", "Your turn. From zero, do two steps of Gauss–Seidel.")
