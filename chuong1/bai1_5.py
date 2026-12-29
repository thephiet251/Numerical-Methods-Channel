import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.5", ten="Fixed-point iteration: a priori and a posteriori error",
    bia=("Fixed-point:", "when to stop?", "a priori, a posteriori", r"\frac{q}{1-q}\,|x_n-x_{n-1}|"),
    mo_ta="Two error estimates, two jobs. The a priori estimate predicts the number of steps for x = 5/x² + 2 with error 10⁻⁴, before you start. The a posteriori estimate uses the last change to stop much earlier. With key-by-key instructions for a pocket calculator: Ans, CALC and the stored variables A and B.",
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
        self.canh("There are two error estimates. ^The a priori estimate uses only the first step, so you know it before you iterate. ^The a posteriori estimate uses the last change, so you only know it after each step.",
                  None, (r"~|x_n - \bar x| \le \frac{q^n}{1-q}\,|x_1 - x_0| \qquad\text{a priori}", XANH), (r"|x_n - \bar x| \le \frac{q}{1-q}\,|x_n - x_{n-1}| \qquad\text{a posteriori}", CAM), td="Two error estimates", nghi=0.9)
        self.canh("The a priori estimate predicts the number of steps. ^{x₁|x one} is 2.8, so the first change is 0.3. ^Put it in. ^So 0.64 to the n must be at most this small number.",
                  r"~x_1 = 2.8,\quad |x_1 - x_0| = 0.3", r"\frac{0.64^n}{0.36}\times 0.3 \le 10^{-4}", r"0.64^n \le 1.2\times 10^{-4}", td="A priori: predict n", nghi=0.8)
        self.canh("Take logarithms on the calculator. ^Type the log of 1.2 × 10⁻⁴, divided by the log of 0.64, and press equals. ^You get 20.229. ^Round up. At most 21 steps are needed.",
                  None, r"~\ln(1.2\times 10^{-4}) \div \ln(0.64)\;\;\boxed{=}", r"20.229\ldots", (rf"n \ge 20.229\ldots \;\Rightarrow\; n = {NTN}", LUC), td="Calculator: solve for n", nghi=0.9)
        assert NTN == 21 and f"{int(1000 * np.log(1.2e-4) / np.log(Q)) / 1000}" == "20.229"
        assert [f"{v:.6f}" for v in X[1:4]] == ["2.800000", "2.637755", "2.718623"] and f"{abs(X[2] - X[1]):.6f}" == "0.162245"
        self.canh("The a posteriori estimate gives a stopping rule. ^We want it to be at most the tolerance. ^The last change must be at most 0.36 over 0.64, times the tolerance. ^That is 0.00005625. ^Round this one down, to be safe.",
                  r"~\frac{q}{1-q}\,|x_n - x_{n-1}| \le 10^{-4}", r"|x_n - x_{n-1}| \le \frac{0.36}{0.64}\times 10^{-4}", r"= 0.00005625", (r"\to\; 0.000056", LUC), td="A posteriori: when to stop", nghi=0.8)

        # Bấm máy bỏ túi
        self.het_hinh()
        self.bang_rong(co=54, buff=0.36)
        self.canh("Now the pocket calculator. The short way uses the Ans key. ^Type 2.5 and press equals. Now Ans holds the starting point. ^Type the formula, with Ans in place of x. ^Then keep pressing equals. Each press is one step.",
                  r"2.5\;\;\boxed{=} \qquad (\mathrm{Ans} = x_0)", r"5 \div \mathrm{Ans}^2 + 2", [(r"\boxed{=}\;\; 2.8 \qquad \boxed{=}\;\; 2.637755 \qquad \boxed{=}\;\; 2.718623 \;\ldots", LUC)], td="Calculator, way 1: Ans", nghi=0.9)
        self.het_hinh()
        self.bang_rong(co=54, buff=0.3)
        self.canh("But we also need the last change. Let the calculator show it. ^Type three commands in one line, separated by colons. ^The first one computes the new value, B. ^The second one shows the change, from A to B. ^The third one copies B into A, ready for the next step. ^The letters, the colons and these equals signs are typed with the ALPHA key.",
                  r"B = 5 \div A^2 + 2 \;:\; \mathrm{Abs}(B - A) \;:\; A = B", (r"B = 5 \div A^2 + 2 \qquad \text{new value } x_n", XANH), (r"\mathrm{Abs}(B-A) \qquad \text{change } |x_n - x_{n-1}|", CAM), (r"A = B \qquad \text{get ready for the next step}", MUC), (r"\boxed{\text{ALPHA}} \text{ for } A,\; B,\; :\; \text{ and } =", NHAT), td="Calculator, way 2: CALC", nghi=0.9)
        self.het_hinh()
        self.bang_rong(co=54, buff=0.3)
        self.canh("Press CALC. ^For A, enter 2.5. If it asks for B, just press equals. ^The first value appears: 2.8. Press equals, and you see the change, 0.3. Press again, and A is updated. ^Every step is three displays. Next: 2.637755, and the change is 0.162245. ^Stop when the change is at most 0.000056.",
                  r"\boxed{\text{CALC}}", r"A?\;\; 2.5\;\boxed{=} \qquad B?\;\;\boxed{=}", [r"\phantom{\boxed{=}}\;\; 2.8 \qquad\;\;\; \boxed{=}\;\; 0.3 \qquad\;\;\; \boxed{=}\;\; 2.8"], r"\boxed{=}\;\; 2.637755 \quad \boxed{=}\;\; 0.162245 \quad \boxed{=}\;\; 2.637755", (r"\text{stop when the change} \le 0.000056", LUC), td="Press CALC, then = = =", nghi=1)

        self.het_hinh()
        ht = [0, 1, 2, 3, None, N - 2, N - 1, N]
        rows = [[r"\vdots", r"\vdots", r"\vdots"] if n is None else [str(n), (f"{X[n]:.6f}", LUC if n == N else MUC), "" if n == 0 else (f"{abs(X[n] - X[n - 1]):.6f}", LUC if n == N else MUC)] for n in ht]
        t = self.bang_so(["n", "x_n", "|x_n - x_{n-1}|"], rows, (1, 3, 3.4), x=-3.8, co=48, cao=0.66)
        self.canh(f"Here is what you see. ^The steps jump around the root, and the changes shrink by about half. ^At step {N}, the change is below 0.000056. Stop. ^The root is about {X[N]:.4f}.",
                  FadeIn(t[0]), [FadeIn(r) for r in t[1:6]], [FadeIn(r) for r in t[6:]], None, td="Compute", nghi=0.7)
        self.canh(f"We stopped after {N} steps, not 21. ^The a priori estimate is pessimistic, because it uses the largest slope every time. ^The a posteriori estimate looks at what really happens.", None, None, nghi=0.8)

        self.het_hinh()
        self.bang_rong()
        self.canh("Which way do we round here? ^Round q up. A larger q gives a larger, safer error. ^Round the number of steps up. ^But round the stopping limit down. ^One question decides every case: which side keeps the promise?",
                  (r"q: \text{ round up } \uparrow", LUC), (r"n: \text{ round up } \uparrow", LUC), (r"\text{stopping limit: round down } \downarrow", CAM), (r"\text{Which side keeps the promise?}", XANH), td="Rounding: which way?", nghi=0.9)
        self.nho([r"\text{a priori: } \frac{q^n}{1-q}|x_1-x_0|", r"\text{a posteriori: } \frac{q}{1-q}|x_n-x_{n-1}|", "#Round q up, and the stopping limit down."],
                 "To recap. ^Predict the number of steps with the a priori estimate. ^Stop with the a posteriori estimate. ^And round q up, and the stopping limit down.")
        self.luyen([r"x = \ln(x+2) \quad\text{on } [1,2]", r"x_0 = 1,\quad \text{error} \le 10^{-3}"], "Use the a posteriori estimate. When can you stop?", "Your turn. Find q, use the a posteriori estimate, and tell me when you can stop.")
