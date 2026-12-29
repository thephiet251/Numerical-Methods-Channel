import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.10", ten="Gauss–Seidel: use the new values right away",
    bia=("Gauss–Seidel", "beats Jacobi", "use new values at once", r"x_2^{\text{new}} \leftarrow x_1^{\text{new}}"),
    mo_ta="Gauss–Seidel changes one small thing in Jacobi's method: use each new value as soon as you have it. The same system now needs 4 steps instead of 6, and fewer calculator memories. See the comparison and round the final answer safely.",
    luyen="8x₁ + x₂ − x₃ = 8, x₁ − 7x₂ + 2x₃ = −4, 2x₁ + x₂ + 9x₃ = 12. From zero, compute X⁽²⁾ by Gauss–Seidel.",
    dap_an="X⁽¹⁾ = (1, 0.714286, 1.031746), X⁽²⁾ = (1.039683, 1.014739, 0.989544). The exact solution is (1, 1, 1).",
    the="gauss seidel, jacobi method, iterative methods, convergence speed, linear systems")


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
assert S(3) > 1e-3 > S(4)
_a, _b = np.array([[8, 1, -1], [1, -7, 2], [2, 1, 9.0]]), np.array([8, -4, 12.0])
_y, _e = gs(_a, _b, 2), np.linalg.solve(_a, _b)
print("BT 2.10", _y[1:], _e)


class Bai2_10(Bai):
    def construct(self):
        self.mo("Gauss–Seidel", [he("10x_1 & - x_2 & + 2x_3 & = 6", "-x_1 & + 11x_2 & - x_3 & = 22", "2x_1 & - x_2 & + 10x_3 & = -10"), r"\text{error} \le 10^{-3}"],
                "Jacobi solved this system in six steps. Change one small thing, and four steps are enough.")
        self.bang(-6.3, 6.0, 2.2, 50, 0.45)
        self.canh("In Jacobi's method, every new value uses only old values. ^But when you compute {x₂|x two}, the new {x₁|x one} is already there. ^So use it. ^And for {x₃|x three}, use both new values.",
                  None, None, [r"x_1 = \tfrac{1}{10}(6 + x_2 - 2x_3)", r"x_2 = \tfrac{1}{11}(22 + \boxed{x_1} + x_3)"], r"x_3 = \tfrac{1}{10}(-10 - 2\boxed{x_1} + \boxed{x_2})", td="Use new values at once")
        self.bang(0.6, 6.2, 2.2, 50, 0.45)
        cu, self.dong = self.dong, []
        self.canh("Do the first step by hand. ^{x₁|x one} is 0.6, as before. ^{x₂|x two} is 22.6 over 11, not 22 over 11. ^And {x₃|x three} is −0.9145.",
                  None, r"x_1 = \tfrac{6}{10} = 0.6", r"x_2 = \tfrac{22 + 0.6}{11} = 2.054545", r"x_3 = \tfrac{-10 - 1.2 + 2.054545}{10} = -0.914545", nghi=0.8)
        self.dong += cu
        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("The calculator likes this method. ^No extra letters are needed, because each new value simply replaces the old one. ^Start with B and C equal to zero, and keep pressing equals.",
                  None, [r"A = (6+B-2C)\div 10 :", r"B = (22+A+C)\div 11 :", r"C = (-10-2A+B)\div 10"], (r"\text{start: } B = C = 0", CAM), td="On a calculator", nghi=0.8)
        self.het_hinh()
        rows = [["0", "0", "0", "0", ""]] + [[str(m), *(f"{v:.6f}" for v in X[m]), (f"{S(m):.6f}", LUC if m == 4 else MUC)] for m in range(1, 5)]
        t = self.bang_so(["m", "x_1", "x_2", "x_3", r"\tfrac37\Delta_m"], rows, (0.9, 2.5, 2.5, 2.6, 2.4), x=-5.5, co=48, cao=0.85)
        self.canh("The matrix is diagonally dominant, so this converges, too. Here q is again 0.3. ^One, two, ^three, ^and after four steps, the bound is 0.00012. Stop.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(t[2]), FadeIn(t[3])], FadeIn(t[4]), FadeIn(t[5]), td="Iterate", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["", r"\text{Jacobi}", r"\text{Gauss--Seidel}"], [[r"\text{steps}", "6", ("4", LUC)], [r"\text{true error}", r"2.9\times 10^{-4}", (r"2.6\times 10^{-5}", LUC)], [r"\text{memory}", r"\text{old and new}", (r"\text{one copy}", LUC)]], (3, 3.6, 3.8), x=-5.2, co=50, cao=0.95)
        self.canh("Compare the two. ^Four steps instead of six. ^A true error about ten times smaller. ^And only one copy of the values. ^Usually Gauss–Seidel wins. But not always: there are systems where only one of the two converges.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), FadeIn(t[3]), None, td="Jacobi or Gauss–Seidel?", nghi=0.8)
        assert 2.5e-5 < abs(X[4] - [1, 2, -1]).max() <= 2.6e-5
        self.het_hinh()
        self.bang_rong(co=54)
        self.canh("And rounding? ^Never round while you iterate. Let the memories A, B, C carry all digits. ^At the end, the bound is 0.00012, ^so now three decimals are safe: 0.00012 plus 0.0005 is still below 0.001. ^The answer is 1.000, 2.000, −1.000. ^Write the zeros. They tell the reader that these digits are correct.",
                  None, None, r"\text{method: } 0.00012", (r"0.00012 + 0.0005 = 0.00062 < 0.001", LUC), (r"X \approx (1.000,\ 2.000,\ -1.000)", LUC), None, td="Rounding: write the zeros", nghi=0.9)
        self.nho(["#Use every new value at once.", r"\text{diagonally dominant} \Rightarrow \text{converges}", "#Final zeros carry information. Write them."],
                 "To recap. ^Use each new value at once. ^A strong diagonal guarantees convergence. ^And write final zeros, because they carry information.")
        self.luyen([he("8x_1 & + x_2 & - x_3 & = 8", "x_1 & - 7x_2 & + 2x_3 & = -4", "2x_1 & + x_2 & + 9x_3 & = 12")], "From zero, compute two Gauss–Seidel steps.", "Your turn. From zero, do two steps of Gauss–Seidel.")
