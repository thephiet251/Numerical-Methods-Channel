import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="2.1", ten="Why pivoting matters: a tiny pivot ruins the answer",
    bia=("A tiny pivot", "ruins it all", "rounding at work", r"0.0003\,x_1+3x_2=2.0001"),
    mo_ta="Solve one small system twice with four decimals. Divide by a tiny pivot and x₁ comes out as 0. Swap the two equations first, and the same four decimals give the right answer. See exactly where the rounding error grows.",
    luyen="0.002x₁ + 4x₂ = 4.002, x₁ + x₂ = 2, with three significant digits. Solve it with and without swapping.",
    dap_an="Exact solution (1, 1). Without swapping the factor is 500, everything rounds to −2000x₂ = −2000, so x₂ = 1.00 and x₁ = 0/0.002 = 0. After swapping, 4.00x₂ = 4.00, so x₂ = 1.00 and x₁ = 1.00.",
    the="partial pivoting, gaussian elimination, rounding error, small pivot, numerical stability")


class Bai2_1(Bai):
    def construct(self):
        H = he(r"0.0003x_1 &+ 3x_2 &= 2.0001", r"x_1 &+ x_2 &= 1")
        self.mo("One system, two answers", [H, r"\text{Round every step to 4 decimals.}"],
                "Two people solve the same system. Both round to four decimals. One gets the right answer, and the other one gets zero. What went wrong?")
        self.bang_rong()
        self.canh("The exact solution is one third, and two thirds. ^Now eliminate {x₁|x one} the usual way. ^The pivot is 0.0003, ^so the factor is 1 over 0.0003. That is 3333.3333.",
                  [H, (r"x_1 = \tfrac13,\quad x_2 = \tfrac23", LUC)], None, None, (r"m = \frac{1}{0.0003} \approx 3333.3333", CAM), td="Person 1: just start")
        self.canh("Multiply the first equation by it, and subtract. ^The numbers become huge. ^{x₂|x two} is 0.6667. So far, so good.",
                  None, r"~-9998.9999\,x_2 = -6665.9999", (r"x_2 \approx 0.6667", LUC))
        self.canh("Now go back for {x₁|x one}. ^Three times 0.6667 is 2.0001. ^Subtract, and nothing is left. ^So {x₁|x one} is zero. Completely wrong.",
                  r"x_1 = \frac{2.0001 - 3\times 0.6667}{0.0003}", r"= \frac{2.0001 - 2.0001}{0.0003}", None, (r"x_1 = 0 \quad\text{(exact: } 0.3333\text{)}", DO), nghi=0.9)
        self.canh("Look at the damage. ^{x₂|x two} is off by only 0.00003. ^But in {x₁|x one}, this error is multiplied by 3 over 0.0003. That is ten thousand. ^A tiny pivot turns a tiny error into a big one.",
                  None, r"~\Delta x_2 \approx 0.000033", (r"\Delta x_1 = \frac{3}{0.0003}\,\Delta x_2 = 10\,000\times 0.000033 = 0.33", DO), None, td="Rounding: where it grows", nghi=0.9)

        self.het_hinh()
        self.bang_rong()
        self.canh("The second person swaps the two equations first. ^Now the pivot is 1, the largest number in the column. ^The factor is 0.0003. Small, not huge.",
                  he(r"x_1 &+ x_2 &= 1", r"0.0003x_1 &+ 3x_2 &= 2.0001"), None, (r"m = \frac{0.0003}{1} = 0.0003", CAM), td="Person 2: swap first")
        self.canh("Subtract. ^{x₂|x two} is again 0.6667. ^And {x₁|x one} is 1 minus 0.6667. ^That is 0.3333. All four decimals are right.",
                  r"~2.9997\,x_2 = 1.9998", (r"x_2 \approx 0.6667", LUC), r"x_1 = 1 - 0.6667", (r"x_1 = 0.3333", LUC), nghi=0.9)
        self.canh("The same error in {x₂|x two} goes into {x₁|x one}, but multiplied by 1. ^So nothing grows.",
                  None, (r"\Delta x_1 = 1\times\Delta x_2 = 0.000033", LUC), nghi=0.8)
        # Kết luận: vì sao không nên lấy pivot quá nhỏ
        self.het_hinh()
        self.bang_rong()
        self.canh("So why should we avoid a tiny pivot? ^Call the pivot p. To find {x₁|x one}, we must divide by p. ^So the error in {x₂|x two} is divided by p as well. ^If p is tiny next to the other numbers, this factor is huge. ^And the elimination factor m is huge for the same reason.",
                  None, r"x_1 = \frac{b_1 - a_{12}x_2}{p}", r"|\Delta x_1| = \left|\frac{a_{12}}{p}\right|\,|\Delta x_2|", (r"p \text{ tiny} \;\Rightarrow\; |a_{12}/p| \text{ huge}", DO), (r"\text{and } m = a_{21}/p \text{ is huge too}", CAM), td="Why not a tiny pivot?", nghi=0.8)
        self.het_hinh()
        t = self.bang_so([r"\text{pivot } p", "a_{12}/p", r"\Delta x_2", r"\Delta x_1", "x_1"],
                         [["0.0003", (r"10\,000", DO), "0.000033", ("0.33", DO), ("0", DO)], ["1", ("1", LUC), "0.000033", ("0.000033", LUC), ("0.3333", LUC)]], (2.4, 2.4, 2.6, 2.6, 2.2), x=-6.1, y=1.9, co=52, cao=0.95)
        for k, (doi, moc, ben) in enumerate(((2, 1, LEFT), (2, 1, RIGHT), (2, 1, LEFT), (1, 2, LEFT), (1, 2, LEFT))):
            t[doi][k].align_to(t[moc][k], ben)
        self.canh("Put the two people side by side. ^With the tiny pivot, the error grows ten thousand times, and the answer is lost. ^With pivot 1, the same error stays the same size. ^So a tiny pivot is not zero, and the method still runs. But dividing by it makes every small rounding error big. That is why we avoid it.",
                  FadeIn(t[0]), FadeIn(t[1]), FadeIn(t[2]), FadeIn(chu("Dividing by a tiny pivot makes small errors big.", 40, CAM).move_to([0, -1.9, 0])), td="Tiny pivot or large pivot", nghi=1)
        self.het_hinh()
        self.nho(["#Take the largest number in the column as pivot.", r"|m| \le 1 \Rightarrow \text{rounding errors do not grow}", "#Swapping equations never changes the solution."],
                 "To recap. ^In each column, choose the largest number, in size, as the pivot. ^Then every factor is at most one, so rounding errors do not grow. ^And swapping two equations is always allowed.")
        self.luyen([he(r"0.002x_1 &+ 4x_2 &= 4.002", r"x_1 &+ x_2 &= 2")], "Three significant digits: solve with and without swapping.", "Your turn. Keep three significant digits. Solve it with, and without, swapping.")
