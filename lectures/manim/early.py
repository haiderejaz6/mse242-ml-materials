"""MSE-242 Lectures 1-10: week 1-5 concept scenes split into A/B lectures, plus new scenes.

Existing scenes are reused unchanged by subclassing (new class names keep manim-slides files apart).
"""
from mse242 import *
from mse242 import next_slide_after
from manim import Polygon, SurroundingRectangle, ReplacementTransform, Indicate, UR, UL
import pathlib
import sys

_here = pathlib.Path(__file__).resolve().parent
for _n in range(1, 6):
    sys.path.insert(0, str(_here.parent / f"week{_n:02d}"))
import w01_concepts as w01c  # noqa: E402
import w02_concepts as w02c  # noqa: E402
import w03_concepts as w03c  # noqa: E402
import w04_concepts as w04c  # noqa: E402
import w05_concepts as w05c  # noqa: E402


def reuse(cls, name):
    """Subclass an existing week scene under a new, unique name."""
    return type(name, (cls,), {"max_duration_before_split_reverse": None,
                               "next_slide": next_slide_after})


def scatter(ax, xs, ys, color=BLUE, r=0.08):
    return VGroup(*[Dot(ax.c2p(x, y), radius=r, color=color) for x, y in zip(xs, ys)])


# =============================== Lecture 1 ===============================
class L01_S1_Title(Base):
    def construct(self):
        self.title("Why Machine Learning", "in Materials Engineering?", 1, 1,
                   "Welcome. Today: why ML matters for materials, what it is, and the map of the course.")


L01_S2_SearchSpace = reuse(w01c.S02_SearchSpace, "L01_S2_SearchSpace")
class L01_S2b_Guess(Base):
    def construct(self):
        self.guess("How long for one number?", ["You need the band gap of one new compound.", "How long does each route take?"],
                   ["make it and measure it", "one DFT calculation", "a trained ML model"],
                   notes="Collect three guesses on the board as powers of ten in seconds. The next slide reveals them one by one.")


L01_S3_CostLadder = reuse(w01c.S03_CostLadder, "L01_S3_CostLadder")
L01_S4_WhatIsML = reuse(w01c.S04_WhatIsML, "L01_S4_WhatIsML")
L01_S5_FourJobs = reuse(w01c.S05_FourJobs, "L01_S5_FourJobs")


class L01_S6_Roadmap(Base):
    def construct(self):
        hd = header("The road through the semester")
        self.play(FadeIn(hd))
        tb = table([["weeks", "we learn", "materials example"],
                    ["1-2", "data: where it comes from, how it lies", "Materials Project, PBE gaps"],
                    ["3-5", "features, regression, honest testing", "band gaps, bulk moduli"],
                    ["6-8", "classification, trees, leakage", "metal or not, steels"],
                    ["10-11", "clustering, PCA, images", "micrographs"],
                    ["12-13", "neural networks", "band gaps again"],
                    ["14-15", "CNNs, graphs, ML potentials", "defects, crystals, MD"],
                    ["16", "inverse design, self-driving labs", "choose the next alloy"]],
                   [1.3, 4.8, 3.6], 0.6, 20)
        under(tb, hd, 0.5); keep_in(tb)
        self.play(FadeIn(tb[0]))
        for r in tb[1:]:
            self.play(FadeIn(r), run_time=0.35)
        self.next_slide(notes="Week 9 is mid-semester exams. Each week: two lectures, one lab. Every lecture ends with "
                              "a short paper worksheet in pairs.")


class L01_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Too many candidate materials to test them all",
                   "ML learns patterns from known data to rank the rest",
                   "Four jobs: regression, classification, unsupervised, generative"],
                  "sort eight problems by task type", "the ML workflow end to end, and a band-gap game")


# =============================== Lecture 2 ===============================
class L02_S1_Title(Base):
    def construct(self):
        self.title("The ML Workflow", "End to End", 2, 1,
                   "One full pass through the workflow, then a game: you against a model on band gaps.")


L02_S2_Pipeline = reuse(w01c.S06_Pipeline, "L02_S2_Pipeline")


class L02_S3_Split(Base):
    def construct(self):
        hd = header("Hold some data back")
        self.play(FadeIn(hd))
        full = Rectangle(width=9.0, height=1.0, fill_color=LIGHT, fill_opacity=1, stroke_color=BLUE)
        under(full, hd, 0.8).set_x(0)
        lab = T("all labelled compounds", 24).move_to(full)
        self.play(FadeIn(full), FadeIn(lab))
        self.next_slide(notes="Before any modelling, split.")
        tr = Rectangle(width=7.2, height=1.0, fill_color=LIGHT, fill_opacity=1, stroke_color=BLUE).align_to(full, LEFT).align_to(full, UP)
        te = Rectangle(width=1.8, height=1.0, fill_color=PALE, fill_opacity=1, stroke_color=ORANGE).next_to(tr, RIGHT, buff=0)
        lt = T("training (80%)", 24).move_to(tr)
        le = T("test (20%)", 22, ORANGE).move_to(te)
        self.play(ReplacementTransform(full, VGroup(tr, te)), ReplacementTransform(lab, lt), FadeIn(le))
        b = bullets(["The model learns only from the training part",
                     "The test part plays the role of new materials",
                     "Look at the test score once, at the end"], 26)
        b.next_to(tr, DOWN, buff=0.7).align_to(hd, LEFT)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="Testing on training data is like marking an exam you wrote the answers for. "
                              "Worksheet Q3 asks exactly this.")


class L02_S4_Baseline(Base):
    def construct(self):
        self.guess("Is this model any good?", ["A model predicts bulk modulus with an", "average error of 40 GPa. Is it a good model?"],
                   ["yes", "no", "cannot tell"],
                   notes="C. We need something to compare with. Always predicting the mean of our bulk modulus data is off by "
                         "about 61 GPa, so 40 is better than nothing. On a set of similar alloys, 40 GPa could be hopeless.")
        self.clear_all()
        hd = header("Always ask: better than what?")
        self.play(FadeIn(hd))
        tb = table([["task", "lazy baseline"],
                    ["regression", "predict the mean of the training targets"],
                    ["classification", "predict the most common class"]], [3.0, 6.6], 0.75, 24)
        under(tb, hd, 0.6); keep_in(tb)
        self.play(FadeIn(tb))
        self.next_slide(notes="A baseline costs one line of code and tells you what 'no learning' scores.")
        msg = card("A model is only useful if it clearly beats the baseline\non data it has never seen.", FW - 1.2,
                   1.2, fill=PALE, stroke=ORANGE, size=26).next_to(tb, DOWN, buff=0.7)
        self.play(FadeIn(msg))
        self.next_slide(notes="Worksheet Q4: the 'always 0 eV' model looks good on exact matches because many "
                              "compounds are metals. Accuracy can flatter a lazy model.")


class L02_S5_Wrap(Base):
    def construct(self):
        self.wrap(["Collect, featurize, train, evaluate, use",
                   "Split first; test only on held-out data",
                   "Compare every model with a lazy baseline"],
                  "you vs the model: guess six band gaps", "where materials data comes from and its errors")


# =============================== Lecture 3 ===============================
class L03_S1_Title(Base):
    def construct(self):
        self.title("Experiment, DFT", "and Their Errors", 3, 2,
                   "Our models are only as good as the numbers they learn from. Today: where those numbers come from.")


L03_S2_Sources = reuse(w02c.S02_Sources, "L03_S2_Sources")
class L03_S2b_Guess(Base):
    def construct(self):
        self.guess("Is silicon an accident?", ["PBE gives silicon about half its measured gap.", "What will it do for GaN, diamond and NaCl?"],
                   ["too small for all of them", "too large for all of them", "sometimes small, sometimes large"],
                   notes="A, as the next slide shows. Ask why the difference between A and C matters: an error that always goes "
                         "the same way can be corrected.")


L03_S3_PBEGap = reuse(w02c.S03_PBEGap, "L03_S3_PBEGap")


class L03_S4_Formation(Base):
    def construct(self):
        hd = header("Formation energy and the convex hull")
        self.play(FadeIn(hd))
        calc = lines(["Compound AB:  E = -9.00 eV per formula unit",
                      "Elements:  A = -3.50 eV/atom,  B = -4.00 eV/atom",
                      "Formation energy = [-9.00 - (-3.50 - 4.00)] / 2",
                      "= -0.75 eV/atom   (negative: stable vs elements)"], 24)
        calc[3].set_color(GREEN)
        under(calc, hd, 0.5)
        for i, c in enumerate(calc):
            if i == 2:
                self.ask("Work out the formation energy per atom.\nIs AB stable against its elements?", -1.2,
                         notes="Give them one minute. Remind them: AB has two atoms per formula unit.")
            self.play(FadeIn(c), run_time=0.5)
        self.next_slide(notes="Per atom, so compounds of different sizes compare. The worksheet uses a different compound.")
        ax, deco = axes([0, 1, 0.25], [-0.9, 0.1, 0.2], "fraction of B", "eV/atom", 5.6, 2.4,
                        xnum=[0, 0.5, 1], ynum=[-0.8, -0.4, 0])
        g = VGroup(ax, deco).move_to([-1.4, -2.2, 0]); keep_in(g)
        hull = [(0, 0), (0.33, -0.55), (0.5, -0.75), (1, 0)]
        hl = VGroup(*[Line(ax.c2p(*hull[i]), ax.c2p(*hull[i + 1]), color=BLUE, stroke_width=5) for i in range(3)])
        on = scatter(ax, [p[0] for p in hull], [p[1] for p in hull], BLUE, 0.1)
        off = Dot(ax.c2p(0.8, -0.2), radius=0.11, color=ORANGE)
        hull_at = -0.75 + (0.8 - 0.5) / 0.5 * 0.75
        dl = DashedLine(ax.c2p(0.8, -0.2), ax.c2p(0.8, hull_at), color=ORANGE, stroke_width=4)
        self.play(Create(ax), FadeIn(deco), Create(hl), FadeIn(on))
        self.play(FadeIn(off), Create(dl))
        t = lines(["on the hull: stable", "above: metastable,", "by 0.10 eV/atom"], 22)
        t[0].set_color(BLUE); t[1].set_color(ORANGE); t[2].set_color(ORANGE)
        side(t, ax, 0.4)
        self.play(FadeIn(t))
        self.next_slide(notes="Hull at x = 0.8 is -0.30 eV/atom (on the line from AB at 0.5 to pure B). The orange "
                              "compound at -0.20 sits 0.10 eV/atom above it: it would decompose into AB + B. "
                              "Materials Project reports this as energy above hull.")


class L03_S5_Wrap(Base):
    def construct(self):
        self.wrap(["Experiment and DFT both carry errors; know which you have",
                   "PBE underestimates band gaps, not by a constant factor",
                   "Stability = distance from the convex hull"],
                  "formation energy, a hull, and PBE vs experiment", "databases and dirty data")


# =============================== Lecture 4 ===============================
class L04_S1_Title(Base):
    def construct(self):
        self.title("Databases", "and Dirty Data", 4, 2,
                   "Where to get materials data in bulk, and the mistakes hiding in it.")


L04_S2_Databases = reuse(w02c.S05_Databases, "L04_S2_Databases")
L04_S3_MessyData = reuse(w02c.S04_MessyData, "L04_S3_MessyData")


class L04_S4_Clean(Base):
    def construct(self):
        hd = header("A cleaning checklist")
        self.play(FadeIn(hd))
        tb = table([["check", "example", "usual fix"],
                    ["duplicates", "same compound, same source, twice", "keep one"],
                    ["units", "density in kg/m³ next to g/cm³", "convert"],
                    ["missing", "no value for the target", "drop the row"],
                    ["impossible", "negative band gap", "check source, drop"],
                    ["mixed sources", "PBE gaps next to measured", "keep one kind"],
                    ["real outlier", "diamond's very high modulus", "keep it!"]],
                   [2.3, 4.6, 2.6], 0.62, 21, fills={(6, 2): "#E8F5E9"})
        under(tb, hd, 0.5); keep_in(tb)
        self.play(FadeIn(tb[0]), *[FadeIn(r[:2]) for r in tb[1:]])
        self.ask("What would you do with each one? One of them needs no fix.", -2.9,
                 notes="Pairs, one minute. Then reveal the fixes row by row.")
        for r in tb[1:]:
            self.play(FadeIn(r[2]), run_time=0.4)
            self.next_slide()
        self.next_slide(notes="The last row matters most: an extreme value is not an error if it is real physics. "
                              "Two polymorphs with the same formula are not duplicates either. Write down every "
                              "cleaning step so others can repeat it.")


class L04_S5_Wrap(Base):
    def construct(self):
        self.wrap(["MP, OQMD, JARVIS, AFLOW: big, free, mostly DFT",
                   "Check duplicates, units, missing, impossible, mixed",
                   "Do not delete real extremes; record every step"],
                  "find six problems in one table", "turning a formula into numbers")


# =============================== Lecture 5 ===============================
class L05_S1_Title(Base):
    def construct(self):
        self.title("One Formula,", "Many Numbers", 5, 3,
                   "A model needs numbers. Today: how to turn a chemical formula into a row of features.")


L05_S2_Formula = reuse(w03c.S02_Formula, "L05_S2_Formula")


class L05_S3_Stats(Base):
    def construct(self):
        hd = header("Statistics over the elements: MgCl₂")
        self.play(FadeIn(hd))
        given = T("Pauling electronegativity:  Mg 1.31,  Cl 3.16", 24, GREY)
        under(given, hd, 0.5)
        self.play(FadeIn(given))
        tb = table([["feature", "working", "value"],
                    ["fraction Mg, Cl", "1 of 3 atoms, 2 of 3", "0.33, 0.67"],
                    ["mean", "0.33 × 1.31 + 0.67 × 3.16", "2.54"],
                    ["range", "3.16 - 1.31", "1.85"],
                    ["mean abs. deviation", "0.33 × 1.23 + 0.67 × 0.62", "0.82"],
                    ["min, max", "", "1.31, 3.16"]], [3.0, 4.6, 2.0], 0.66, 22)
        tb.next_to(given, DOWN, buff=0.45).align_to(given, LEFT); keep_in(tb)
        self.play(FadeIn(tb[0]), *[FadeIn(r[0]) for r in tb[1:]])
        self.ask("Work out the mean and the range before you see them.", -3.4,
                 notes="One minute on paper. Watch for the common slip: a plain average (2.24) that ignores that there are "
                       "two Cl for each Mg.")
        for r in tb[1:]:
            self.play(FadeIn(r[1:]), run_time=0.5)
            self.next_slide()
        msg = card("22 element properties × 6 statistics → one row of ~130 numbers (Magpie)", FW - 1.2, 0.9,
                   fill=PALE, stroke=ORANGE, size=22).next_to(tb, DOWN, buff=0.45)
        self.play(FadeIn(msg))
        self.next_slide(notes="Fractions are by atoms. Repeat for melting point, radius, valence electrons and so on. "
                              "The worksheet does NaCl and Fe2O3. matminer's ElementProperty does it in one line.")


class L05_S4_Blind(Base):
    def construct(self):
        hd = header("What composition cannot see")
        self.play(FadeIn(hd))
        tb = table([["", "diamond", "graphite"],
                    ["formula", "C", "C"],
                    ["Magpie row", "identical", "identical"],
                    ["band gap", "5.5 eV", "≈ 0 (semimetal)"],
                    ["hardness", "hardest known", "soft, a lubricant"]], [2.8, 3.0, 3.4], 0.7, 24,
                   fills={(2, 1): "#F8D7D7", (2, 2): "#F8D7D7"})
        under(tb, hd, 0.6); keep_in(tb)
        for i, r in enumerate(tb):
            if i == 2:
                self.ask("Two very different materials. In how many of the\n132 features do they differ?", -2.6,
                         notes="Take a few numbers from the class. The answer is zero.")
            self.play(FadeIn(r), run_time=0.4)
        self.next_slide(notes="Composition features are structure-blind. Fine for screening across chemistries, "
                              "useless for choosing between polymorphs. Week 14 fixes this with crystal graphs.")


class L05_S5_Wrap(Base):
    def construct(self):
        self.wrap(["Featurize: formula → fractions → element statistics",
                   "Mean, range, deviation of each element property",
                   "Composition features cannot tell polymorphs apart"],
                  "featurize NaCl and Fe₂O₃ by hand", "vectors, distance and nearest neighbours")


# =============================== Lecture 6 ===============================
class L06_S1_Title(Base):
    def construct(self):
        self.title("Vectors, Distance", "and Neighbours", 6, 3,
                   "Each compound is now a row of numbers: a point in space. Close points should behave alike.")


L06_S2_Matrix = reuse(w03c.S03_Matrix, "L06_S2_Matrix")
L06_S3_Distance = reuse(w03c.S04_Distance, "L06_S3_Distance")
class L06_S3b_Std(Base):
    def construct(self):
        hd = header("One standard deviation, by hand")
        self.play(FadeIn(hd))
        data = T("Melting points of four compounds (K):  200, 800, 1000, 1600", 26)
        under(data, hd, 0.5)
        self.play(FadeIn(data))
        self.ask("Mean first. Then: how far is a typical compound from it?", -1.0,
                 notes="Let them guess the typical distance before any formula: somewhere between 100 and 700.")
        tb = table([["value", "minus mean", "squared", "z"],
                    ["200", "-700", "490,000", "-1.4"], ["800", "-100", "10,000", "-0.2"],
                    ["1000", "+100", "10,000", "+0.2"], ["1600", "+700", "490,000", "+1.4"]], [2.0, 2.4, 2.4, 2.0], 0.6, 24)
        mean = T("mean = 3600 / 4 = 900 K", 26, BLUE).next_to(data, DOWN, buff=0.35).align_to(hd, LEFT)
        tb.next_to(mean, DOWN, buff=0.35).align_to(hd, LEFT)
        std = T("std = square root of (1,000,000 / 4) = 500 K", 26, BLUE).next_to(tb, DOWN, buff=0.35).align_to(hd, LEFT)
        self.play(FadeIn(mean))
        self.play(FadeIn(tb[0][:3]), *[FadeIn(r[:3]) for r in tb[1:]])
        self.next_slide(notes="Square the distances so that minus signs do not cancel.")
        self.play(FadeIn(std))
        self.next_slide(notes="Average the four squares, then take the square root to get back to kelvin. StandardScaler divides by "
                              "n as we do here; pandas .std() divides by n - 1 and would give 577.")
        z = T("z = (value - mean) / std:  no units, spread 1", 26, GREEN).next_to(std, DOWN, buff=0.3).align_to(hd, LEFT)
        self.play(FadeIn(z), FadeIn(tb[0][3]), *[FadeIn(r[3]) for r in tb[1:]])
        self.next_slide(notes="Now melting point and electronegativity are both measured in 'typical distances from the mean', so "
                              "neither drowns the other.")


L06_S4_Nearest = reuse(w03c.S05_Nearest, "L06_S4_Nearest")


class L06_S5_KNN(Base):
    def construct(self):
        hd = header("k nearest neighbours: average, or vote")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 4, 1], [0, 4, 1], "feature 1 (scaled)", "feature 2 (scaled)", 4.6, 4.0)
        plot_left(ax, deco, -2.8, -0.8)
        pts = [(0.6, 3.2, 0.4), (1.2, 2.4, 1.1), (2.6, 2.9, 1.8), (1.7, 1.2, 2.6), (3.3, 1.0, 3.4), (2.2, 2.0, 1.5),
               (3.5, 3.4, 0.9)]
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.1, color=BLUE) for x, y, _ in pts])
        vals = VGroup(*[T(f"{g}", 18, BLUE).next_to(ax.c2p(x, y), UR, buff=0.05) for x, y, g in pts])
        self.play(Create(ax), FadeIn(deco), FadeIn(dots), FadeIn(vals))
        q = (2.0, 2.5)
        qd = Dot(ax.c2p(*q), radius=0.13, color=ORANGE)
        ql = T("?", 26, ORANGE, "BOLD").next_to(qd, UL, buff=0.05)
        self.play(FadeIn(qd), FadeIn(ql))
        self.ask("Guess\nits gap\n(eV)", 0.6, 3.6, 2.4, notes="Numbers are band gaps in eV. The orange point is a new compound. Ask how "
                 "they guessed: most will have looked at the closest points, which is the method.")
        d = sorted(pts, key=lambda p: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)[:3]
        lns = VGroup(*[DashedLine(ax.c2p(*q), ax.c2p(x, y), color=ORANGE, stroke_width=3) for x, y, _ in d])
        self.play(Create(lns))
        avg = sum(p[2] for p in d) / 3
        txt = lines(["3 nearest gaps:", ", ".join(f"{p[2]}" for p in d), f"average = {avg:.2f} eV", "",
                     "classification:", "majority vote", "", "k small: jumpy", "k large: blurry"], 24)
        txt[2].set_color(ORANGE); txt[4].set_color(BLUE)
        side(txt, ax, 0.5)
        self.play(FadeIn(txt[:3]))
        self.next_slide(notes="Regression: average the neighbours' targets. Scale features first or the biggest "
                              "column decides who is 'near' (worksheet Q1).")
        self.play(FadeIn(txt[3:]))
        self.next_slide(notes="k is our first hyperparameter: chosen by validation, not by the training fit.")


class L06_S6_Wrap(Base):
    def construct(self):
        self.wrap(["Rows are points; features are axes",
                   "Scale features before measuring distance",
                   "kNN predicts from the k closest known compounds"],
                  "distances and neighbours by hand", "fitting a straight line")


# =============================== Lecture 7 ===============================
class L07_S1_Title(Base):
    def construct(self):
        self.title("Fitting a Line", "", 7, 4,
                   "Our first model with parameters: a straight line, fitted by least squares.")


L07_S2_LeastSquares = reuse(w04c.S02_LeastSquares, "L07_S2_LeastSquares")
L07_S3_Metrics = reuse(w04c.S05_Metrics, "L07_S3_Metrics")


class L07_S4_R2(Base):
    def construct(self):
        hd = header("R²: how much better than the mean?")
        self.play(FadeIn(hd))
        xs = np.array([1, 2, 3, 4, 5, 6])
        ys = np.array([2.0, 3.5, 3.0, 5.5, 5.0, 7.0])
        k, b0 = np.polyfit(xs, ys, 1)
        panels = []
        for j, (name, f, col) in enumerate([("baseline: the mean", lambda x: ys.mean(), GREY),
                                             ("fitted line", lambda x: k * x + b0, BLUE)]):
            ax, deco = axes([0, 7, 1], [0, 8, 2], "x", "y", 4.0, 3.2)
            g = VGroup(ax, deco).move_to([-2.7 + 5.4 * j, -0.2, 0])
            keep_in(g)
            ln = Line(ax.c2p(0.5, f(0.5)), ax.c2p(6.5, f(6.5)), color=col, stroke_width=5)
            res = VGroup(*[Line(ax.c2p(x, y), ax.c2p(x, f(x)), color=RED, stroke_width=4) for x, y in zip(xs, ys)])
            dots = scatter(ax, xs, ys, INK, 0.08)
            t = T(name, 22, col).next_to(g, UP, buff=0.15)
            panels.append((ax, deco, ln, res, dots, t))
        for ax, deco, ln, res, dots, t in panels:
            self.play(Create(ax), FadeIn(deco), FadeIn(dots), Create(ln), FadeIn(t), run_time=0.8)
            self.play(Create(res))
        self.ask("Compare the red sticks. R² = 0 means no better than the mean.\nWhere is this line between 0 and 1?", -3.1,
                 notes="Vote: near 0.3, 0.6 or 0.9.")
        ss_tot = ((ys - ys.mean()) ** 2).sum()
        ss_res = ((ys - (k * xs + b0)) ** 2).sum()
        eq = T(f"R² = 1 - {ss_res:.1f} / {ss_tot:.1f} = {1 - ss_res / ss_tot:.2f}", 28, BLUE, "BOLD").move_to([0, -3.1, 0])
        self.play(FadeIn(eq))
        self.next_slide(notes="Red sticks are residuals. R² compares the squared sticks of the line with those of the "
                              "mean baseline. R² = 0: no better than the mean. Negative R² on test data: worse than "
                              "the mean. Always report MAE too, in real units.")


class L07_S5_Wrap(Base):
    def construct(self):
        self.wrap(["Least squares picks the line with the smallest squared residuals",
                   "MAE and RMSE in real units; R² against the mean baseline",
                   "A model must beat the baseline to be worth anything"],
                  "fit a line, measure it honestly", "gradient descent and many features")


# =============================== Lecture 8 ===============================
class L08_S1_Title(Base):
    def construct(self):
        self.title("Gradient Descent", "and Many Features", 8, 4,
                   "How a computer finds the best weights when there is no formula: walk downhill.")


L08_S2_Descent = reuse(w04c.S03_Descent, "L08_S2_Descent")


class L08_S3_Rate(Base):
    def construct(self):
        hd = header("The learning rate: step size")
        self.play(FadeIn(hd))
        f = lambda w: (w - 3) ** 2
        panels = []
        for k, (name, lr, col) in enumerate([("small: slow", 0.15, GREEN), ("too big: overshoots", 0.95, RED)]):
            ax, deco = axes([0, 6, 1], [0, 9, 3], "w", "loss", 4.2, 3.4)
            g = VGroup(ax, deco).move_to([-2.7 + 5.4 * k, -0.3, 0]); keep_in(g)
            self.play(Create(ax), FadeIn(deco), Create(curve(ax, f, 0, 6, BLUE, 60, 4)),
                      FadeIn(T(f"rate {lr}", 24, col, "BOLD").next_to(g, UP, buff=0.15)), run_time=0.8)
            panels.append((ax, g, name, lr, col))
        self.ask("Six steps each from w = 0.2.\nWhich one ends closer to the bottom?", -3.1,
                 notes="Many students expect the bigger step to win.")
        for ax, g, name, lr, col in panels:
            w = 0.2
            d = Dot(ax.c2p(w, f(w)), radius=0.1, color=col)
            self.add(d)
            for _ in range(6):
                w2 = w - lr * 2 * (w - 3)
                self.play(Create(Line(ax.c2p(w, f(w)), ax.c2p(w2, f(w2)), color=col, stroke_width=3)),
                          d.animate.move_to(ax.c2p(w2, f(w2))), run_time=0.3)
                w = w2
            self.play(FadeIn(T(name, 24, col, "BOLD").next_to(g, DOWN, buff=0.2)))
        self.next_slide(notes="Left: steady progress. Right: each step jumps across the valley; a little bigger and "
                              "it diverges. The worksheet tries two rates on a real loss.")


L08_S4_Multi = reuse(w04c.S04_Multi, "L08_S4_Multi")


class L08_S4b_Row(Base):
    def construct(self):
        hd = header("One row times the weights")
        self.play(FadeIn(hd))
        tb = table([["feature", "this compound", "weight", "product"],
                    ["volume per atom", "+0.5", "-25.7", "-12.9"], ["melting point", "+1.0", "+44.6", "+44.6"],
                    ["electronegativity", "-1.0", "+11.9", "-11.9"], ["valence electrons", "0.0", "+9.3", "0.0"]],
                   [3.2, 2.5, 1.8, 1.9], 0.65, 24)
        under(tb, hd, 0.5)
        cap = T("features are standardised: 0 is an average compound, +1 is one std above", 22, GREY)
        cap.next_to(tb, DOWN, buff=0.25).align_to(hd, LEFT)
        self.play(*[FadeIn(r[:3]) for r in tb], FadeIn(cap))
        self.ask("b = 136 GPa. Predict the bulk modulus of this compound.", -2.3,
                 notes="An invented compound, with the weights from the last slide. b is the prediction for an average "
                       "compound, because all its features are 0.")
        self.play(*[FadeIn(r[3]) for r in tb])
        eq = lines(["sum of products = -12.9 + 44.6 - 11.9 + 0 = 19.8", "K = 19.8 + 136 = about 156 GPa"], 28)
        eq[1].set_color(GREEN)
        eq.next_to(cap, DOWN, buff=0.6).align_to(hd, LEFT)
        self.play(FadeIn(eq))
        self.next_slide(notes="Multiply pair by pair, then add: a dot product. X @ w does this for every row of the table at once. The "
                              "same sum comes back inside a neuron in lecture 21.")


class L08_S5_Parity(Base):
    def construct(self):
        hd = header("The parity plot: one picture of a model")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 300, 100], [0, 300, 100], "measured bulk modulus (GPa)", "predicted (GPa)", 4.6, 4.6,
                        xnum=[0, 100, 200, 300], ynum=[0, 100, 200, 300])
        plot_left(ax, deco, -2.4, -0.7)
        rng = np.random.default_rng(3)
        x = rng.uniform(20, 280, 40)
        y = np.clip(x + rng.normal(0, 18, 40) - 0.12 * (x - 150), 5, 295)
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(300, 300), color=GREY, stroke_width=3)
        self.play(Create(ax), FadeIn(deco), Create(diag))
        self.play(FadeIn(scatter(ax, x, y, BLUE, 0.07)))
        txt = lines(["On the line:", "perfect.", "", "Spread: error size.", "", "Tilt: model pulls", "extremes to the",
                     "middle (common!)"], 24)
        txt[5].set_color(ORANGE)
        side(txt, ax, 0.5)
        self.play(FadeIn(txt))
        self.next_slide(notes="Synthetic data for illustration. High measured values are under-predicted and low ones "
                              "over-predicted: typical of regularised or averaging models. Always plot this; one "
                              "number hides it.")


class L08_S6_Wrap(Base):
    def construct(self):
        self.wrap(["Gradient descent: step against the slope, repeat",
                   "Learning rate too small crawls, too big overshoots",
                   "Many features: one weight each; check with a parity plot"],
                  "gradient descent by hand, two learning rates", "curves and overfitting")


# =============================== Lecture 9 ===============================
class L09_S1_Title(Base):
    def construct(self):
        self.title("Curves and", "Overfitting", 9, 5,
                   "More flexible models fit training data better. Do they predict better?")


L09_S2_Overfit = reuse(w05c.S02_Overfit, "L09_S2_Overfit")
class L09_S2b_Guess(Base):
    def construct(self):
        self.guess("Keep adding flexibility", ["We raise the polynomial degree from 1 to 10.", "Sketch two curves: error on the training data,", "and error on new data."],
                   ["both keep falling", "training falls, new data falls then rises", "both fall, then rise"],
                   notes="B. Let two students draw their curves on the board before the next slide.")


L09_S3_UCurve = reuse(w05c.S03_UCurve, "L09_S3_UCurve")


class L09_S3b_Names(Base):
    def construct(self):
        hd = header("Names for the two ends, and for the data")
        self.play(FadeIn(hd))
        cs = VGroup(card("left end: underfit\nHIGH BIAS\ntoo simple, wrong in the\nsame way every time", 4.6, 2.3, size=26),
                    card("right end: overfit\nHIGH VARIANCE\ntoo flexible, changes with\nevery new training set", 4.6, 2.3, fill=PALE, stroke=ORANGE, size=26))
        cs.arrange(RIGHT, buff=0.5).next_to(hd, DOWN, buff=0.5)
        self.play(FadeIn(cs))
        self.next_slide(notes="Link to the last slides: degree 1 is high bias, degree 7 is high variance.")
        bar = VGroup()
        for name, use, w, f in [("training", "fit the weights", 5.4, LIGHT), ("validation", "choose the model", 2.2, "#E3F1E4"),
                                ("test", "once, at the end", 2.1, PALE)]:
            bar.add(card(f"{name}\n{use}", w, 1.1, fill=f, size=24))
        bar.arrange(RIGHT, buff=0).next_to(cs, DOWN, buff=0.7).set_x(0)
        self.play(FadeIn(bar))
        self.play(FadeIn(T("We find the sweet spot on validation data, not on the test data.", 26, RED).next_to(bar, DOWN, buff=0.5)))
        self.next_slide(notes="Validation data: rows held back from training and used to compare models. If we chose the degree on the "
                              "test set, the test score would no longer be an honest exam. Cross-validation, next lecture, reuses "
                              "the training rows for this job.")


class L09_S4_Bowing(Base):
    def construct(self):
        hd = header("Physics gives the curve a shape: bowing")
        self.play(FadeIn(hd))
        eq = card("Eg(x) = (1 - x)·Eg(A) + x·Eg(B) - b·x(1 - x)", FW - 1.2, 0.9, size=26)
        under(eq, hd, 0.5)
        self.play(FadeIn(eq))
        ax, deco = axes([0, 1, 0.25], [0, 3.6, 1], "x in InₓGa₁₋ₓN", "band gap (eV)", 5.0, 3.4,
                        xnum=[0, 0.5, 1], ynum=[0, 1, 2, 3])
        plot_left(ax, deco, -2.4, -1.6)
        lin = lambda x: (1 - x) * 3.4 + x * 0.7
        bow = lambda x: lin(x) - 1.4 * x * (1 - x)
        self.play(Create(ax), FadeIn(deco))
        self.play(Create(curve(ax, lin, 0, 1, GREY, 20, 3)))
        self.play(Create(curve(ax, bow, 0, 1, BLUE)))
        txt = lines(["GaN 3.4 eV", "InN 0.7 eV", "b ≈ 1.4 eV", "", "grey: straight mix", "blue: with bowing", "",
                     "a degree-2 model", "with a reason"], 22)
        txt[5].set_color(BLUE); txt[7].set_color(GREEN); txt[8].set_color(GREEN)
        side(txt, ax, 0.5)
        self.play(FadeIn(txt))
        self.next_slide(notes="Vegard-like linear mixing plus a quadratic bowing term. Choosing the model form from "
                              "physics beats trying degree 15. Bowing parameters for InGaN are debated (1.4 to 2.5 eV); "
                              "1.4 is a common value.")


class L09_S5_LearningCurves(Base):
    def construct(self):
        hd = header("Learning curves: would more data help?")
        self.play(FadeIn(hd))
        specs = [("too simple", lambda n: 0.55 - 0.15 * math.exp(-n / 2), lambda n: 0.60 + 0.5 * math.exp(-n / 2),
                  "both high, close: more data will not help"),
                 ("too flexible", lambda n: 0.05 + 0.08 * (1 - math.exp(-n / 3)), lambda n: 0.25 + 0.8 * math.exp(-n / 4),
                  "big gap, closing: more data helps")]
        for j, (name, tr, va, msg) in enumerate(specs):
            ax, deco = axes([0, 10, 2], [0, 1.2, 0.5], "training rows", "error", 4.2, 3.2)
            g = VGroup(ax, deco).move_to([-2.7 + 5.4 * j, -0.2, 0]); keep_in(g)
            self.play(Create(ax), FadeIn(deco), Create(curve(ax, tr, 0.3, 10, BLUE)),
                      Create(curve(ax, va, 0.3, 10, ORANGE)), FadeIn(T(name, 24, INK, "BOLD").next_to(g, UP, buff=0.15)))
            self.ask("Would more rows help this model?", -3.4, notes="Blue is training error, orange is validation error.")
            self.play(FadeIn(keep_in(T(msg, 20, GREY).next_to(g, DOWN, buff=0.2))))
            self.next_slide(notes=["Underfitting: training and validation error meet at a high level. A more flexible "
                                   "model or better features would help; more rows will not.",
                                   "Overfitting: low training error, much higher validation error, gap still closing. "
                                   "More data (or regularisation) helps."][j])
        leg = T("blue: training error   orange: validation error", 22).move_to([0, -3.4, 0])
        self.play(FadeIn(leg))
        self.next_slide(notes="sklearn.model_selection.learning_curve draws these in one call.")


class L09_S6_Wrap(Base):
    def construct(self):
        self.wrap(["Training error always falls with flexibility; test error does not",
                   "Physics (bowing) can choose the model shape",
                   "Learning curves say: more data, or a better model?"],
                  "which model is honest?", "cross-validation and regularisation")


# =============================== Lecture 10 ===============================
class L10_S1_Title(Base):
    def construct(self):
        self.title("Cross-Validation", "and Regularisation", 10, 5,
                   "One test split is a noisy judge. Today: a fairer judge, and a way to tame flexible models.")


L10_S2_KFold = reuse(w05c.S04_KFold, "L10_S2_KFold")
L10_S3_Regularise = reuse(w05c.S05_Regularise, "L10_S3_Regularise")
L10_S4_Choose = reuse(w05c.S06_Choose, "L10_S4_Choose")


class L10_S5_Spread(Base):
    def construct(self):
        hd = header("Report the spread, not just the mean")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 3, 1], [0.4, 0.8, 0.1], "", "fold MAE (eV)", 5.0, 3.6, ynum=[0.4, 0.5, 0.6, 0.7, 0.8])
        plot_left(ax, deco, -2.4, -0.6)
        self.play(Create(ax), FadeIn(deco))
        A = [0.52, 0.61, 0.55, 0.66, 0.58]
        B = [0.50, 0.70, 0.45, 0.62, 0.53]
        for i, (name, v, col) in enumerate([("model A", A, BLUE), ("model B", B, ORANGE)]):
            x0 = 1 + i
            ds = VGroup(*[Dot(ax.c2p(x0 + (k - 2) * 0.06, y), radius=0.09, color=col) for k, y in enumerate(v)])
            m, s = np.mean(v), np.std(v, ddof=1)
            bar = Line(ax.c2p(x0 + 0.25, m - s), ax.c2p(x0 + 0.25, m + s), color=col, stroke_width=5)
            mk = Line(ax.c2p(x0 + 0.15, m), ax.c2p(x0 + 0.35, m), color=col, stroke_width=5)
            lab = T(f"{name}\n{m:.2f} ± {s:.2f}".split("\n")[0], 20, col).next_to(ax.c2p(x0, 0.4), DOWN, buff=0.15)
            lab2 = T(f"{m:.2f} ± {s:.2f}", 20, col).next_to(lab, DOWN, buff=0.08)
            self.play(FadeIn(ds), FadeIn(lab), run_time=0.6)
            self.play(Create(bar), Create(mk), FadeIn(lab2), run_time=0.6)
        txt = lines(["B's mean is lower,", "but the spreads", "overlap a lot.", "", "Not clearly better.",
                     "Prefer the simpler", "or steadier model."], 24)
        txt[4].set_color(RED)
        side(txt, ax, 0.5)
        self.play(FadeIn(txt))
        self.next_slide(notes="A: 0.58 ± 0.05; B: 0.56 ± 0.10 (sample standard deviation). A 0.02 eV difference "
                              "inside a 0.05 to 0.10 spread is noise. Worksheet Q1 asks the same question with "
                              "different numbers.")


class L10_S6_Wrap(Base):
    def construct(self):
        self.wrap(["k-fold CV: every row is tested once; report mean ± spread",
                   "Ridge and lasso shrink weights; alpha sets how much",
                   "Choose alpha by CV; touch the test set once"],
                  "cross-validation and choosing alpha", "classification and logistic regression (week 6)")
