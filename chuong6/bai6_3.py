import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi


THONG_TIN = dict(
    ma="6.3", ten="The implicit scheme: stable for every step",
    bia=("Stable for", "every step", "the implicit scheme", r"-\lambda u_{i-1}+(1+2\lambda)u_i-\lambda u_{i+1}"),
    mo_ta="With λ = 1 the explicit scheme explodes. The implicit one solves a small system at each step and stays calm, whatever the step. But stable is not the same as accurate, and rounding still tells you something.",
    luyen="u_t = u_xx, ends at 0, start 4x(1 − x), h = 0.25, k = 0.0625. Take one implicit step.",
    dap_an="λ = 1: 3a − b = 0.75 and −2a + 3b = 1, so a = 13/28 ≈ 0.4643 and b = 9/14 ≈ 0.6429.",
    the="implicit scheme, heat equation, unconditional stability, tridiagonal system, finite differences")

A = np.array([[3, -1], [-2, 3]])
u1 = np.linalg.solve(A, [.5, 1])
u2 = np.linalg.solve(A, u1)
w = np.linalg.solve(A, [.36, .57])
assert [f"{v:.4f}" for v in (*u1, *u2)] == ["0.3571", "0.5714", "0.2347", "0.3469"]
S = np.abs(np.linalg.inv(np.diag([3] * 3) + np.diag([-1] * 2, 1) + np.diag([-1] * 2, -1))).sum(axis=1).max()
assert S < 1 and [f"{v:.4f}" for v in w] == ["0.2357", "0.3471"]


class Bai6_3(Bai):
    def construct(self):
        self.mo("Stable for every step", [r"u_t = u_{xx},\qquad h = 0.25,\quad k = 0.0625", r"\lambda = 1"],
                "In the last video, lambda equal to 1 was a disaster. Now we keep the same big step, change one small thing, and everything stays calm.")
        self.bang_rong(buff=0.45, co=56)
        self.canh("The explicit scheme uses the old neighbours. ^The implicit scheme uses the new neighbours instead. ^We don't know them yet. ^So collect all the new values on the left side. ^Each row of the grid becomes a small system of equations.",
                  (r"\text{explicit: new} = \text{old} + \lambda\,(\text{old neighbours} - 2\cdot\text{old})", NHAT), (r"\text{implicit: new} = \text{old} + \lambda\,(\text{new neighbours} - 2\cdot\text{new})", XANH), None, (r"-\lambda\,u_{i-1}^{\text{new}} + (1 + 2\lambda)\,u_i^{\text{new}} - \lambda\,u_{i+1}^{\text{new}} = u_i^{\text{old}}", LUC), None, td="One small change", nghi=0.8)
        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("With lambda 1, the weights are −1, 3, −1. ^The rod is symmetric. Call the outer value a, and the middle value b. ^The first equation is 3 a minus b equals 0.5. ^The second one is −2 a plus 3 b equals 1. ^So a is 5 over 14, and b is 4 over 7.",
                  (r"-u_{i-1} + 3u_i - u_{i+1} = u_i^{\text{old}}", XANH), r"u_1 = u_3 = a,\qquad u_2 = b", None, he("3a & - b & = 0.5", "-2a & + 3b & = 1"), (r"a = \tfrac{5}{14} \approx 0.3571,\qquad b = \tfrac47 \approx 0.5714", LUC), td="First step", nghi=0.9)
        self.canh("For the next step, only the right side changes. ^Now a is 0.2347, and b is 0.3469.",
                  "~" + he("3a & - b & = 0.3571", "-2a & + 3b & = 0.5714"), (r"a \approx 0.2347,\qquad b \approx 0.3469", LUC), td="Second step", nghi=0.8)
        self.het_hinh()
        t = self.bang_so([r"u(0.5,\,t)", "t = 0", "t = 0.0625", "t = 0.125"], [[r"\text{explicit}", "1", ("0", DO), ("1", DO)], [r"\text{implicit}", "1", ("0.5714", XANH), ("0.3469", XANH)], [r"\text{true}", "1", ("0.4378", LUC), ("0.2361", LUC)]], (2.8, 2, 3, 3), x=-5.4, co=56, cao=0.95)
        self.canh("Compare the middle of the rod. ^The explicit scheme goes to 0, and back to 1. ^The implicit one goes down smoothly. ^But look at the true values: 0.44 and 0.24. We are off by more than 0.1. ^So stable does not mean accurate. For accuracy, we still need smaller steps.",
                  [FadeIn(t[0])], FadeIn(t[1]), FadeIn(t[2]), FadeIn(t[3]), FadeIn(chu("Stable does not mean accurate.", 42, DO).move_to([0, -2.6, 0])), td="Stable, but accurate?", nghi=0.9)
        self.het_hinh()
        self.bang_rong(buff=0.42)
        self.canh("Why does it never explode? ^Write the new value like this. ^It is an average of the old value and the new neighbours. The weights are positive for every lambda, and they add up to 1. ^So the largest temperature can never grow.",
                  None, (r"u_i^{\text{new}} = \frac{u_i^{\text{old}} + \lambda u_{i-1}^{\text{new}} + \lambda u_{i+1}^{\text{new}}}{1 + 2\lambda}", XANH), r"\frac{1}{1+2\lambda} + \frac{2\lambda}{1+2\lambda} = 1", (r"\max|u^{\text{new}}| \le \max|u^{\text{old}}|\quad \text{for every } \lambda", LUC), td="Why it is stable", nghi=0.8)

        self.canh("The same is true for rounding errors. ^Suppose you round the first step to 0.36 and 0.57. ^The next step gives 0.2357 and 0.3471, instead of 0.2347 and 0.3469. ^The error went from 0.003 down to 0.001. The scheme makes it smaller. ^Meanwhile, the method itself is off by 0.1. So four decimals are enough here. Two of them already tell the whole story.",
                  "~" + r"0.3571,\ 0.5714 \;\to\; 0.36,\ 0.57", None, r"0.2347,\ 0.3469 \;\to\; 0.2357,\ 0.3471", (r"\text{error: } 0.003 \;\to\; 0.001", LUC), (r"\text{error of the method: } \approx 0.1", DO), td="Rounding errors shrink", nghi=0.8)
        self.nho([r"-\lambda u_{i-1} + (1+2\lambda)u_i - \lambda u_{i+1} = u_i^{\text{old}}", r"\text{stable for every } \lambda", "#Stable is not the same as accurate."],
                 "To recap. ^Solve one small system for each time step. ^The scheme is stable for every lambda. ^But for accuracy, you still need small steps.")
        self.luyen([r"u_t = u_{xx},\qquad u(x,0) = 4x(1-x)", r"h = 0.25,\qquad k = 0.0625"], "The ends stay at 0. Take one implicit step.", "Your turn. Take one implicit step. And with that, you have reached the end of the course. Well done.")
