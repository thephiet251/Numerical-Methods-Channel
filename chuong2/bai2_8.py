import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.8", ten="Jacobi diverges? Swap the equations",
    bia=("Jacobi", "diverges?", "swap the equations", r"\|T\|_\infty < 1"),
    mo_ta="The same two equations, written in a different order: one order explodes, the other converges. See why with the matrix T and its ∞-norm and 1-norm, learn to find the right order in seconds, then solve a 3×3 system with the a priori and a posteriori error estimates and a pocket calculator.",
    luyen="2x₁ + 7x₂ = 9, 6x₁ − x₂ = 5. Put the equations in the right order, then compute X⁽³⁾ from zero.",
    dap_an="Swap: x₁ = (5 + x₂)/6, x₂ = (9 − 2x₁)/7. X⁽¹⁾ = (0.833333, 1.285714), X⁽²⁾ = (1.047619, 1.047619), X⁽³⁾ = (1.007937, 0.986395). Exact: (1, 1).",
    the="jacobi method, infinity norm, one norm, a priori error, a posteriori error, divergence, diagonal dominance, reorder equations, iterative methods")

# Hệ 2 ẩn: thứ tự sai (P) và thứ tự đúng (R)
P, R = [(0, 0)], [(0.0, 0.0)]
for _ in range(4):
    a, b = P[-1]
    P.append((3 - 2 * b, 4 - 3 * a))
    a, b = R[-1]
    R.append(((4 - b) / 3, (3 - a) / 2))
assert P[1:] == [(3, 4), (-5, -5), (13, 19), (-35, -35)]
T0 = np.array([[0, -2], [-3, 0]])
assert (T0 @ T0 == 6 * np.eye(2)).all()

# Hệ 3 ẩn sau khi đổi chỗ hai dòng đầu
A, B = np.array([[4, 1, -1], [1, 5, -1], [1, -1, 6.0]]), np.array([7, 12, -7.0])
D = np.diag(np.diag(A))
T, C = np.linalg.solve(D, D - A), np.linalg.solve(D, B)
assert np.allclose(60 * T, [[0, -15, 15], [-12, 0, 12], [-10, 10, 0]])
assert np.allclose(60 * abs(T).sum(1), [30, 24, 20]) and np.allclose(60 * abs(T).sum(0), [22, 25, 27])
X = [np.zeros(3)]
for _ in range(6):
    X.append(T @ X[-1] + C)
S = lambda m: abs(X[m] - X[m - 1]).max()
S1 = lambda m: 0.45 / 0.55 * abs(X[m] - X[m - 1]).sum()
assert S(4) > 1e-2 >= S(5) and S1(5) > 1e-2 >= S1(6) and np.allclose(np.linalg.solve(A, B), [1, 2, -1])
SB = lambda q, d: np.log(1e-2 * (1 - q) / d) / np.log(q)
assert abs(S(1) - 2.4) < 1e-12 and 5.316 < abs(X[1]).sum() <= 5.317 and 8.90 < SB(0.5, 2.4) < 8.91 and 8.60 < SB(0.45, 5.317) < 8.61
_y = [np.zeros(2)]
for _ in range(3):
    _y.append(np.array([(5 + _y[-1][1]) / 6, (9 - 2 * _y[-1][0]) / 7]))
print("BT 2.8", _y[1:], X[5], S(5), S1(5), S1(6))


class Bai2_8(Bai):
    def construct(self):
        self.mo("The order matters", [he("x_1 & + 2x_2 & = 3", "3x_1 & + x_2 & = 4")], "The solution of this system is 1, 1. Let's try Jacobi on it, and see what happens.")
        self.bang_rong()
        self.canh("Solve the first equation for {x₁|x one}, and the second for {x₂|x two}.", r"x_1 = 3 - 2x_2,\qquad x_2 = 4 - 3x_1", td="Just iterate")
        t = self.bang_so(["m", "0", "1", "2", "3", "4"], [["x_1", *((f"{a}", DO if abs(a) > 5 else MUC) for a, _ in P)], ["x_2", *((f"{b}", DO if abs(b) > 5 else MUC) for _, b in P)]], (1.4, 1.8, 1.8, 1.8, 1.8, 1.8), y=0.4, co=54, cao=0.95)
        cot_ = lambda j: [FadeIn(VGroup(t[1][j], t[2][j]))]
        self.canh("From zero: ^3 and 4. ^Then −5 and −5. ^Then 13 and 19. ^Then −35. ^It jumps away, further each time. This is divergence.",
                  [FadeIn(t[0]), FadeIn(t[1][0]), FadeIn(t[2][0]), *cot_(1)], cot_(2), cot_(3), cot_(4), cot_(5), None, nghi=0.8)

        # Vì sao phân kỳ
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Why? ^Look at the matrix T. ^By rows, its infinity norm is 3. By columns, its one norm is also 3. ^A norm below 1 would guarantee convergence. Here there is no guarantee. ^And in fact, two steps multiply the error by 2 and by 3. That is 6 times larger. ^So it diverges.",
                  None, r"T = " + mt("0 -2; -3 0"), (r"\|T\|_\infty = 3,\qquad \|T\|_1 = 3", DO), (r"\|T\| \ge 1: \text{ no guarantee}", MUC), (r"\text{two steps: } \text{error} \times 2 \times 3 = \text{error} \times 6", DO), None, td="Why does it diverge?", nghi=0.8)

        # Đổi chỗ
        self.play(*self.xoa(), run_time=0.4)
        self.canh("Now swap the two equations. The solution does not change. ^But the matrix T does: every number is divided by 6. ^Now both norms are one half. ^Below 1, so Jacobi converges from any starting point.",
                  he("3x_1 & + x_2 & = 4", "x_1 & + 2x_2 & = 3"), r"T = \frac{1}{6}" + mt("0 -2; -3 0"), (r"\|T\|_\infty = \tfrac12,\qquad \|T\|_1 = \tfrac12", LUC), (r"\|T\| < 1 \;\Rightarrow\; \text{converges from any } X^{(0)}", LUC), td="Swap the equations", nghi=0.8)
        self.het_hinh()
        t = self.bang_so(["m", "0", "1", "2", "3", "4"], [["x_1", "0", *(f"{a:.4f}" for a, _ in R[1:])], ["x_2", "0", *(f"{b:.4f}" for _, b in R[1:])]], (1.2, 1.4, 2.3, 2.3, 2.3, 2.3), x=-5.9, y=1.6, co=52, cao=1.0)
        self.canh("Start from zero again. ^Now the values move toward 1 and 1. ^Same equations, same method. Only the order is different.",
                  [FadeIn(t[0]), FadeIn(t[1][:2]), FadeIn(t[2][:2])], [FadeIn(t[1][2:]), FadeIn(t[2][2:])], None, td="Now it converges", nghi=0.8)

        # Quy tắc
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("Here is the rule. ^In each row, the diagonal number must be larger than all the other numbers in that row together, without signs. ^This is called strictly diagonally dominant. ^Then the infinity norm of T is below 1, and Jacobi converges. ^If no order works, there is no guarantee. The method may converge, or not.",
                  None, (r"|a_{ii}| > \sum_{j \ne i} |a_{ij}| \quad \text{in every row}", CAM), r"\text{strictly diagonally dominant}", (r"\Rightarrow\; \|T\|_\infty < 1 \;\Rightarrow\; \text{Jacobi converges}", LUC), (r"\text{no such order: no guarantee}", MUC), td="The rule", nghi=0.8)

        # Hệ ba ẩn
        self.play(*self.xoa(), run_time=0.4)
        self.canh("Now three equations. We want an error of at most 0.01. ^Look for the largest number in each row: 5, 4 and 6. ^Each one should stand on the diagonal. ^So swap the first two rows. ^Check: 4 beats 2, 5 beats 2, and 6 beats 2.",
                  he("x_1 & + 5x_2 & - x_3 & = 12", "4x_1 & + x_2 & - x_3 & = 7", "x_1 & - x_2 & + 6x_3 & = -7"), None, None, (he("4x_1 & + x_2 & - x_3 & = 7", "x_1 & + 5x_2 & - x_3 & = 12", "x_1 & - x_2 & + 6x_3 & = -7"), LUC), (r"4 > 1+1,\qquad 5 > 1+1,\qquad 6 > 1+1", LUC), td="Find the right order", nghi=0.8)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("Divide each row by its diagonal number, and T looks like this. ^By rows, the infinity norm is 30 over 60: 0.5. ^By columns, the one norm is 27 over 60: 0.45. ^Both are below 1.",
                  r"T = \frac{1}{60}" + mt("0 -15 15; -12 0 12; -10 10 0"), (r"\text{rows: } \|T\|_\infty = \tfrac{1}{60}\max(30,\ 24,\ 20) = 0.5", CAM), (r"\text{columns: } \|T\|_1 = \tfrac{1}{60}\max(22,\ 25,\ 27) = 0.45", XANH), None, td="Two norms of T", nghi=0.8)
        self.play(*self.xoa(), run_time=0.4)
        self.canh("First, the a priori estimate. ^In the infinity norm, the first step has size 2.4. ^So m is at least 8.91. That is 9 steps. ^In the one norm, the first step has size 5.317, rounded up. ^Now m is at least 8.61. That is also 9 steps.",
                  None, r"\|\cdot\|_\infty:\quad \|X^{(1)} - X^{(0)}\|_\infty = 2.4", (r"\frac{0.5^m}{0.5}\cdot 2.4 \le 10^{-2} \;\Rightarrow\; m \ge 8.91 \;\Rightarrow\; m = 9", CAM), r"\|\cdot\|_1:\quad \|X^{(1)} - X^{(0)}\|_1 \le 5.317", (r"\frac{0.45^m}{0.55}\cdot 5.317 \le 10^{-2} \;\Rightarrow\; m \ge 8.61 \;\Rightarrow\; m = 9", XANH), td="A priori: how many steps?", nghi=0.9)

        # Bấm máy
        self.het_hinh()
        hang = lambda y, a, b, mau: VGroup(*[MathTex(t, font_size=50, color=mau).move_to([x, y, 0], aligned_edge=LEFT) for t, x in ((a, -6.1), (b, 1.6))])
        self.canh("On the pocket calculator, type one line, as in the last video. ^X, Y and C are the new values. ^Then A and B are updated for the next step. ^Press CALC, enter zero for A, B and C, and keep pressing equals.",
                  None, [FadeIn(hang(2.1, r"X = (7 - B + C) \div 4\;:", r"\text{new } x_1", XANH)), FadeIn(hang(1.15, r"Y = (12 - A + C) \div 5\;:", r"\text{new } x_2", XANH)), FadeIn(hang(0.2, r"C = (-7 - A + B) \div 6\;:", r"\text{new } x_3", XANH))],
                  FadeIn(hang(-0.75, r"A = X \;:\; B = Y", r"\text{ready for the next step}", MUC)), FadeIn(MathTex(r"\boxed{\text{CALC}}\qquad A?\;\;0\;\boxed{=}\qquad B?\;\;0\;\boxed{=}\qquad C?\;\;0\;\boxed{=}", font_size=50, color=CAM).move_to([-6.1, -2.1, 0], aligned_edge=LEFT)), td="On a calculator", nghi=0.8)

        # A posteriori
        self.het_hinh()
        tren = lambda v: f"{np.ceil(v * 1e6 - 1e-6) / 1e6:.6f}"
        rows = [["0", "0", "0", "0", "", ""]] + [[str(m), *(f"{v:.6f}" for v in X[m]), (tren(S(m)), LUC if m >= 5 else MUC), (tren(S1(m)), LUC if m >= 6 else MUC)] for m in range(1, 7)]
        t = self.bang_so(["m", "x_1", "x_2", "x_3", (r"\tfrac{0.5}{0.5}\|\Delta X\|_\infty", CAM), (r"\tfrac{0.45}{0.55}\|\Delta X\|_1", XANH)], rows, (0.8, 2.1, 2.1, 2.3, 2.6, 2.6), x=-6.25, co=42, cao=0.66)
        self.canh("Now the a posteriori estimates, one for each norm. ^The values move toward 1, 2 and −1. ^After step 5, the infinity norm estimate is below 0.01. In this norm, stop here. ^The one norm needs one more step.",
                  [FadeIn(t[0]), FadeIn(t[1])], [FadeIn(r) for r in t[2:6]], FadeIn(t[6]), FadeIn(t[7]), td="A posteriori: when to stop", nghi=0.8)
        dap = "(" + r",\ ".join(f"{v:.4f}" for v in X[5]) + ")"
        self.canh("^This is our answer, after 5 steps.", FadeIn(MathTex(r"X^{(5)} \approx " + dap, font_size=50, color=LUC).move_to([0, -3.3, 0])), nghi=1)

        # Kết luận
        self.het_hinh()
        self.bang_rong(co=52)
        self.canh("So why does the order matter so much? ^Jacobi divides each row by its diagonal number. ^A large diagonal gives small numbers in T, so every step makes the error smaller. ^A small diagonal gives large numbers in T, and the error can grow with every step.",
                  None, r"T_{ij} = -\frac{a_{ij}}{a_{ii}} \quad (i \ne j)", (r"\text{large } a_{ii} \Rightarrow \text{small } T \Rightarrow \text{the error shrinks}", LUC), (r"\text{small } a_{ii} \Rightarrow \text{large } T \Rightarrow \text{the error can grow}", DO), td="Conclusion", nghi=0.9)
        self.nho(["#Put the largest number of each row on the diagonal.", r"|a_{ii}| > \sum_{j \ne i} |a_{ij}| \;\Rightarrow\; \|T\|_\infty < 1", r"\|T\| < 1 \;\Rightarrow\; \text{converges},\quad \|T\| \ge 1: \text{ no guarantee}"],
                 "To recap. ^Order the equations so that the largest numbers stand on the diagonal. ^If the diagonal wins in every row, the infinity norm of T is below 1. ^Below 1, Jacobi converges. Otherwise, there is no guarantee.")
        self.luyen([he("2x_1 & + 7x_2 & = 9", "6x_1 & - x_2 & = 5")], "Find the right order, then compute three steps from zero.", "Your turn. Find the right order, and compute three steps from zero.")
