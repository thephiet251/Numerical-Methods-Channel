import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.5", ten="Fixed-point iteration: error and number of steps",
    bia=("Fixed-point:", "when to stop?", "two error formulas", r"\frac{q}{1-q}\,|x_n-x_{n-1}|"),
    mo_ta="Two error formulas, two jobs. Before you start, predict the number of steps for x = 5/x² + 2 with error 10⁻⁴. While you compute, use the last change to stop much earlier. And learn which numbers to round up and which to round down.",
    luyen="x = ln(x + 2) on [1, 2], x₀ = 1, error at most 10⁻³. When can you stop?",
    dap_an="|g'| = 1/(x + 2) ≤ 1/3 = q, so stop when the change is at most 2 × 10⁻³. x₁ = 1.098612, x₂ = 1.130954, x₃ = 1.141338, x₄ = 1.144649, x₅ = 1.145702: the last change is 0.0011, so stop at x₅ ≈ 1.146.",
    the="fixed point iteration, a priori error, a posteriori error, stopping criterion, contraction factor")

g = lambda x: 5 / x**2 + 2
Q, X = 0.64, [2.5]
while len(X) < 2 or Q / (1 - Q) * abs(X[-1] - X[-2]) > 1e-4:
    X.append(g(X[-1]))
N = len(X) - 1
NTN = int(np.ceil(np.log(1e-4 * 0.36 / 0.3) / np.log(Q)))


class Bai1_5(Bai):
    def construct(self):
        self.mo("When can you stop?", [r"x = \frac{5}{x^2} + 2 \quad\text{on } [2.5,\,3]", r"x_0 = 2.5,\quad \text{error} \le 10^{-4}"],
                "In the last lesson we chose a good form. Now the practical question: how many steps do you need, and when can you stop?")
        self.bang_rong()
        self.canh("First, the contraction factor q. ^The slope of g is ten over x cubed, in size. ^It is largest at the left end, 2.5. ^That gives 0.64.",
                  None, r"|g'(x)| = \frac{10}{x^3}", None, (r"q = \frac{10}{2.5^3} = 0.64", LUC), td="Find q")
        self.canh("^And g stays inside the interval, between 2.55 and 2.8. So the method works.", r"g([2.5,\,3]) = [2.55\ldots,\;2.8] \subset [2.5,\,3]", nghi=0.8)
        self.canh("There are two error formulas. ^The first uses only the first step. You can use it before you start. ^The second uses the last change. You use it while you compute.",
                  None, (r"~|x_n - \bar x| \le \frac{q^n}{1-q}\,|x_1 - x_0| \qquad\text{before}", XANH), (r"|x_n - \bar x| \le \frac{q}{1-q}\,|x_n - x_{n-1}| \qquad\text{during}", CAM), td="Two formulas", nghi=0.9)
        self.canh("Predict the number of steps. ^{x₁|x one} is 2.8, so the first change is 0.3. ^Put it in. ^Solve for n: it is at least 20.2. ^Round up. We need 21 steps, at most.",
                  r"~x_1 = 2.8,\quad |x_1 - x_0| = 0.3", r"\frac{0.64^n}{0.36}\times 0.3 \le 10^{-4}", r"0.64^n \le 1.2\times 10^{-4}", r"n \ge 20.2\ldots", (rf"n = {NTN}", LUC), td="Before: predict", nghi=0.8)
        assert NTN == 21
        self.canh("Now the stopping rule. ^Turn the second formula around. ^The last change must be at most 0.36 over 0.64, times the tolerance. ^That is 0.00005625. ^Round this one down, to be safe.",
                  r"~\frac{q}{1-q}\,|x_n - x_{n-1}| \le 10^{-4}", r"|x_n - x_{n-1}| \le \frac{0.36}{0.64}\times 10^{-4}", r"= 0.00005625", (r"\to\; 0.000056", LUC), td="During: when to stop", nghi=0.8)

        self.het_hinh()
        ht = [0, 1, 2, 3, None, N - 2, N - 1, N]
        rows = [[r"\vdots", r"\vdots", r"\vdots"] if n is None else [str(n), (f"{X[n]:.6f}", LUC if n == N else MUC), "" if n == 0 else (f"{abs(X[n] - X[n - 1]):.6f}", LUC if n == N else MUC)] for n in ht]
        t = self.bang_so(["n", "x_n", "|x_n - x_{n-1}|"], rows, (1, 3, 3.4), x=-3.8, co=48, cao=0.66)
        self.canh(f"Start pressing equals. ^The steps jump around the root, and the changes shrink by about half. ^At step {N}, the change is below 0.000056. Stop. ^The root is about {X[N]:.4f}.",
                  FadeIn(t[0]), [FadeIn(r) for r in t[1:6]], [FadeIn(r) for r in t[6:]], None, td="Compute", nghi=0.7)
        self.canh(f"We stopped after {N} steps, not 21. ^The first formula is pessimistic, because it uses the largest slope every time. ^The second one looks at what really happens.", None, None, nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Which way do we round here? ^Round q up. A larger q gives a larger, safer error. ^Round the number of steps up. ^But round the stopping limit down. ^One question decides every case: which side keeps the promise?",
                  (r"q: \text{ round up } \uparrow", LUC), (r"n: \text{ round up } \uparrow", LUC), (r"\text{stopping limit: round down } \downarrow", CAM), (r"\text{Which side keeps the promise?}", XANH), td="Rounding: which way?", nghi=0.9)
        self.nho([r"\text{before: } \frac{q^n}{1-q}|x_1-x_0|", r"\text{during: } \frac{q}{1-q}|x_n-x_{n-1}|", "#Round q up, and the stopping limit down."],
                 "To recap. ^Predict with the first formula. ^Stop with the second. ^And round q up, and the stopping limit down.")
        self.luyen([r"x = \ln(x+2) \quad\text{on } [1,2]", r"x_0 = 1,\quad \text{error} \le 10^{-3}"], "When can you stop?", "Your turn. Find q, find the stopping limit, and tell me when you can stop.")
