import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *
from chung.do_thi import DoThi

THONG_TIN = dict(
    ma="1.1", ten="Where are the roots? Isolating intervals",
    bia=("Where are", "the roots?", "isolating intervals", r"x^3-6x+2=0"),
    mo_ta="Before any method can start, you need an interval with exactly one root. Use the derivative and a short table of signs for x³ − 6x + 2 = 0 and 2ˣ − 5x − 3 = 0, and see when a rounded value is good enough.",
    luyen="Find intervals of length 1, each with exactly one root, for eˣ − 3x = 0.",
    dap_an="f' = eˣ − 3 = 0 at x = ln 3 ≈ 1.10, so there are at most two roots. f(0) = 1, f(1) ≈ −0.28, f(2) ≈ 1.39: the intervals are [0, 1] and [1, 2].",
    the="root isolation, intermediate value theorem, sign change, monotone function, nonlinear equations")

f = lambda x: x**3 - 6 * x + 2
g = lambda x: 2.0**x - 5 * x - 3


class Bai1_1(Bai):
    def construct(self):
        self.mo("Where are the roots?", [r"x^3 - 6x + 2 = 0", r"\text{Find an interval around each root.}"],
                "Every method in this chapter needs a starting interval, with exactly one root inside. So the first job is to find those intervals.")
        D = DoThi((-3.2, 3.2), (-9, 13), so=(-3, -2, 0, 1, 2, 3))
        self.canh("Two facts do the job. ^If f is continuous, and has opposite signs at a and b, there is a root between them. ^If f only goes up, or only goes down, there cannot be a second one.",
                  [FadeIn(D.hinh), Create(D.cong(f))], r"f(a)\,f(b) < 0 \Rightarrow \text{a root}", (r"f' \text{ keeps its sign} \Rightarrow \text{only one}", XANH), td="Two facts", nghi=0.7)
        cuc = VGroup(*[D.diem(s, f(s), CAM) for s in (-2**.5, 2**.5)])
        self.canh("First, where does f turn? ^Set the derivative to zero. ^The turning points are at plus and minus 1.414. ^So the graph has three pieces: up, down, up. At most three roots.",
                  r"~f'(x) = 3x^2 - 6 = 0", [(r"x = \pm\sqrt2 \approx \pm 1.414", CAM), cuc], r"\text{up, down, up: at most 3 roots}", td="Turning points")
        tb = self.bang_so(["x", "f(x)"], [[str(k), (str(f(k)), XANH if f(k) > 0 else DO)] for k in range(-3, 4)], (1.3, 1.6), x=-6.1, y=2.35, cao=0.66)
        self.canh("Now a short table at the integers. ^Watch only the sign. ^Minus at −3, plus at −2. ^Plus at 0, minus at 1. ^Minus at 2, plus at 3.",
                  [*self.xoa(), *[FadeIn(r) for r in tb]], None,
                  *[[FadeIn(SurroundingRectangle(VGroup(tb[i][1], tb[i + 1][1]), color=LUC, buff=0.08)), FadeIn(Line(D.p(a, 0), D.p(a + 1, 0), color=LUC, stroke_width=11))] for i, a in ((1, -3), (4, 0), (6, 2))], td="Look for sign changes")
        self.bang(-2.9, 3.4, 2.2, 46, 0.35)
        self.canh("^Three sign changes, and at most three roots. So each interval holds exactly one.", [(r"[-3,-2]", LUC), (r"[0,1]", LUC), (r"[2,3]", LUC)], nghi=0.9)

        self.het_hinh()
        self.bang()
        E = DoThi((-1.6, 5.4), (-11.5, 6), so=(-1, 4, 5))
        c = np.log2(5 / np.log(2))
        self.canh("A second one, with an exponential. ^The derivative is zero at one point only, near 2.85. ^So the graph goes down, then up: at most two roots.",
                  [r"2^x - 5x - 3 = 0", FadeIn(E.hinh), Create(E.cong(g))], [r"f'(x) = 2^x\ln 2 - 5 = 0", (rf"x \approx {c:.2f}", CAM), FadeIn(E.diem(c, g(c), CAM))], r"\text{at most 2 roots}", td="An exponential")
        self.canh("^At −1, f is 2.5, and at 0, it is −2. ^At 4 it is −7, and at 5 it is 4. ^So the roots are in these two intervals.",
                  r"f(-1) = 2.5,\quad f(0) = -2", r"f(4) = -7,\quad f(5) = 4",
                  [(r"[-1,0] \text{ and } [4,5]", LUC), *[FadeIn(Line(E.p(a, 0), E.p(a + 1, 0), color=LUC, stroke_width=11)) for a in (-1, 4)]], nghi=0.9)

        self.het_hinh()
        self.bang_rong()
        self.canh("What about rounding? ^Here only the sign matters, so one decimal is usually enough. ^But be careful near zero. ^At 0.34, f of the first equation is about −0.0007. Rounded to two decimals, that is zero, and the sign is lost. ^When a value is close to zero, keep more digits.",
                  r"f(4) = -7: \text{ the sign is safe}", None, [r"f(0.34) = 0.34^3 - 6(0.34) + 2", (r"= -0.000696 \;\to\; 0.00\,?", DO)], (r"\text{near zero: keep more digits}", LUC), td="Rounding: is the sign safe?", nghi=0.9)
        self.nho([r"f' = 0 \text{ gives the turning points}", r"f(a)f(b)<0 \Rightarrow \text{a root in } (a,b)", "#Near zero, keep more digits to be sure of the sign."],
                 "To recap. ^Find where f turns. ^Then look for sign changes in a short table. ^And when a value is close to zero, keep more digits.")
        self.luyen([r"e^x - 3x = 0"], "Find intervals of length 1, each with exactly one root.", "Your turn. Find all the intervals of length one that hold exactly one root.")
