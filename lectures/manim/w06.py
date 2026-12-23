"""MSE-242 Week 6 decks: Lecture 11 (logistic regression), Lecture 12 (judging a classifier)."""
from mse242 import *
from manim import Polygon, ReplacementTransform, ValueTracker, always_redraw, MoveToTarget


def sig(z):
    return 1 / (1 + np.exp(-z))


# =============================== Lecture 11 ===============================
class L11_S1_Title(Base):
    def construct(self):
        self.title("Metal or Not?", "Logistic Regression", 11, 6,
                   "From numbers to labels. Today the model answers a yes/no question: "
                   "is this compound a metal? Recall from week 1: 53% of the band-gap dataset are listed as metals.")


EN = [0.0, 0.1, 0.2, 0.35, 0.5, 0.6, 0.8, 1.1, 1.3, 1.45, 1.6, 1.75, 1.9, 2.0, 2.2, 2.4, 2.6, 2.9]
LAB = [0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1]


class L11_S2_Labels(Base):
    def construct(self):
        hd = header("A label is 0 or 1")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 3, 0.5], [-0.4, 1.4, 0.5], "electronegativity range", "label",
                        8.0, 4.2, xnum=[0, 1, 2, 3], ynum=[0, 1])
        VGroup(ax, deco).move_to([0.2, -0.6, 0])
        self.play(Create(ax), FadeIn(deco))
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.1, color=BLUE if y else ORANGE)
                        for x, y in zip(EN, LAB)])
        key = VGroup(T("1 = non-metal", 22, BLUE), T("0 = metal", 22, ORANGE)).arrange(DOWN, aligned_edge=LEFT)
        key.to_corner(UP + RIGHT, buff=0.6).shift(DOWN * 1.1)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.05), FadeIn(key))
        self.next_slide(notes="Each compound is a dot. Metals sit at 0, non-metals at 1. Ionic "
                              "compounds (large electronegativity range) tend to be non-metals.")
        a, b = np.polyfit(EN, LAB, 1)
        line = ax.plot(lambda x: a * x + b, x_range=[0, 3], color=GREY, stroke_width=5)
        warn = T("a straight line goes below 0 and above 1", 24, RED)
        warn.next_to(hd, DOWN, buff=0.35).align_to(hd, LEFT)
        self.play(Create(line), FadeIn(warn))
        self.next_slide(notes="Linear regression on 0/1 labels predicts values below 0 and above 1, "
                              "which are not probabilities. We need to squash the line.")
        w, c = 4.0, -6.0
        curve = ax.plot(lambda x: sig(w * x + c), x_range=[0, 3, 0.01], color=BLUE, stroke_width=6)
        good = T("squash it: always between 0 and 1", 24, GREEN).move_to(warn, aligned_edge=LEFT)
        self.play(ReplacementTransform(line, curve), ReplacementTransform(warn, good), run_time=1.8)
        self.next_slide(notes="Logistic regression bends the line into an S-curve. Its height is the "
                              "probability of being a non-metal.")


class L11_S3_Sigmoid(Base):
    def construct(self):
        hd = header("The sigmoid turns a score into a probability")
        self.play(FadeIn(hd))
        f1 = T("z = w x + b", 34, INK)
        f2 = T("p = 1 / (1 + e^(-z))", 34, BLUE, "BOLD")
        fs = VGroup(f1, f2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        under(fs, hd, 0.4)
        self.play(FadeIn(f1))
        self.play(FadeIn(f2))
        ax, deco = axes([-6, 6, 2], [0, 1, 0.5], "z", "p", 7.0, 3.2, xnum=[-6, -4, -2, 0, 2, 4, 6], ynum=[0, 0.5, 1])
        VGroup(ax, deco).move_to([0.6, -1.4, 0])
        curve = ax.plot(sig, x_range=[-6, 6, 0.02], color=BLUE, stroke_width=6)
        half = DashedLine(ax.c2p(-6, 0.5), ax.c2p(6, 0.5), color=GREY)
        self.play(Create(ax), FadeIn(deco), Create(curve), Create(half))
        self.next_slide(notes="z is the old linear model. The sigmoid maps any z to a probability. "
                              "z = 0 gives exactly 0.5, the decision threshold.")
        self.ask("z = 4x - 6, x = EN range:\nCu 0.0, GaAs 0.37, NaCl 2.23.\nWhich one comes out wrong?", 1.9, 2.75, 4.7,
                 notes="Cu is a metal; GaAs and NaCl are not. Work out the sign of z for each: negative means metal.")
        ex = [("Cu", 0.0), ("GaAs", 0.37), ("NaCl", 2.23)]
        marks = VGroup()
        for name, x in ex:
            z = 4 * x - 6
            p = sig(z)
            d = Dot(ax.c2p(z, p), radius=0.11, color=ORANGE if p < 0.5 else GREEN)
            lab = T(f"{name}: z = {z:.1f}, p = {p:.2f}", 22, INK)
            marks.add(VGroup(d, lab))
        rows = VGroup(*[m[1] for m in marks]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        rows.to_corner(UP + RIGHT, buff=0.6).shift(DOWN * 1.2)
        for m in marks:
            self.play(FadeIn(m[0], scale=2), FadeIn(m[1]), run_time=0.8)
            self.next_slide()
        note = T("GaAs is a semiconductor: one feature is not enough", 24, RED)
        note.to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note))
        self.next_slide(notes="Model z = 4x - 6 with x = electronegativity range. Cu and NaCl come out "
                              "right; GaAs is called a metal because covalent semiconductors have small "
                              "electronegativity differences. Ask: what feature would help?")


class L11_S4_Boundary(Base):
    def construct(self):
        hd = header("Two features: the boundary is a line")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 3, 1], [0, 5, 1], "feature x1", "feature x2", 5.5, 4.6,
                        xnum=[0, 1, 2, 3], ynum=[0, 1, 2, 3, 4, 5])
        VGroup(ax, deco).move_to([-2.0, -0.9, 0])
        self.play(Create(ax), FadeIn(deco))
        rng = np.random.default_rng(6)
        pts = rng.uniform([0.1, 0.2], [2.9, 4.8], (40, 2))
        z = 2 * pts[:, 0] + pts[:, 1] - 4 + rng.normal(0, 0.6, 40)
        dots = VGroup(*[Dot(ax.c2p(*p), radius=0.08, color=BLUE if zz > 0 else ORANGE)
                        for p, zz in zip(pts, z)])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.03))
        self.next_slide(notes="Blue non-metals, orange metals, now with two features.")
        region = Polygon(ax.c2p(0, 4), ax.c2p(2, 0), ax.c2p(3, 0), ax.c2p(3, 5), ax.c2p(0, 5),
                         stroke_width=0, fill_color=BLUE, fill_opacity=0.12)
        bnd = Line(ax.c2p(0, 4), ax.c2p(2, 0), color=RED, stroke_width=6)
        eq = lines(["z = 2 x1 + 1 x2 - 4", "boundary: z = 0", "x2 = 4 - 2 x1"], 26)
        eq[2].set_color(RED)
        eq.move_to([3.4, 1.0, 0])
        self.play(FadeIn(region), Create(bnd), FadeIn(eq))
        self.next_slide(notes="Setting z = 0 gives a straight line. Shaded side: p above 0.5, predicted "
                              "non-metal. Logistic regression always draws straight boundaries; points "
                              "on the wrong side are its errors. Trees and networks can bend it later.")


class L11_S5_LogLoss(Base):
    def construct(self):
        hd = header("Log loss: confident and wrong costs most")
        self.play(FadeIn(hd))
        sub = under(T("The true answer is metal (0). Cost = -ln(1 - p).", 26), hd, 0.4)
        self.play(FadeIn(sub))
        ax, deco = axes([0, 1, 0.25], [0, 5, 1], "predicted p (non-metal)", "cost", 7.0, 3.8,
                        xnum=[0, 0.5, 1], ynum=[0, 1, 2, 3, 4, 5])
        VGroup(ax, deco).move_to([0, -1.2, 0])
        curve = ax.plot(lambda p: -np.log(1 - p), x_range=[0, 0.993, 0.002], color=BLUE, stroke_width=6)
        self.ask("Model A says p = 0.55. Model B says p = 0.99. Both are wrong.\nHow many times more should B pay?", -1.2,
                 notes="Take numbers: twice, five times, a hundred times?")
        self.play(Create(ax), FadeIn(deco), Create(curve))
        for p, col, txt in [(0.55, ORANGE, "p = 0.55: cost 0.80"), (0.99, RED, "p = 0.99: cost 4.6")]:
            d = Dot(ax.c2p(p, -np.log(1 - p)), radius=0.12, color=col)
            lab = T(txt, 24, col).next_to(d, LEFT if p > 0.9 else RIGHT, buff=0.3)
            self.play(FadeIn(d, scale=2), FadeIn(lab))
            self.next_slide(notes="Training minimises the average of this cost. Being unsure and wrong costs "
                                  "a little; being sure and wrong costs almost six times more. This pushes the "
                                  "model to be honest about uncertainty.")


class L11_S6_Wrap(Base):
    def construct(self):
        self.wrap(["Logistic regression = linear score z, squashed by a sigmoid",
                   "p is a probability; predict the class when p is above 0.5",
                   "The boundary z = 0 is a straight line or plane"],
                  "sigmoids by hand, a one-feature classifier, a boundary",
                  "how to judge a classifier when classes are unequal")


# =============================== Lecture 12 ===============================
class L12_S1_Title(Base):
    def construct(self):
        self.title("Judging", "a Classifier", 12, 6,
                   "Accuracy is the obvious score, and on materials screens it is usually the wrong one.")


def matrix(vals, size=34):
    lab = [["", "predicted stable", "predicted unstable"],
           ["truly stable", "TP", "FN"], ["truly unstable", "FP", "TN"]]
    t = table(lab, [2.8, 3.0, 3.0], 1.2, 24,
              fills={(1, 1): "#E3F1E4", (2, 2): "#E3F1E4", (1, 2): "#FBE3E3", (2, 1): "#FBE3E3"})
    nums = VGroup()
    for (r, c), v in zip([(1, 1), (1, 2), (2, 1), (2, 2)], vals):
        n = T(str(v), size, INK, "BOLD").move_to(t[r][c]).shift(DOWN * 0.15)
        t[r][c][1].scale(0.75).move_to(t[r][c][0].get_top() + DOWN * 0.22)
        nums.add(n)
    return t, nums


class L12_S2_Matrix(Base):
    def construct(self):
        hd = header("The confusion matrix: four boxes")
        self.play(FadeIn(hd))
        intro = under(T("1,000 candidate compounds, 100 truly stable", 28), hd, 0.4)
        self.play(FadeIn(intro))
        t, nums = matrix([60, 40, 30, 870])
        VGroup(t, nums).move_to([0, -0.4, 0])
        self.play(FadeIn(t))
        self.next_slide(notes="Rows are the truth (DFT), columns the prediction. Green diagonal: right. "
                              "Red: wrong. Always write this before any metric.")
        self.play(LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.4))
        self.next_slide(notes="The model flags 90: 60 right, 30 false alarms. It misses 40 stable ones.")
        acc = T("accuracy = (60 + 870) / 1000 = 93%", 28, BLUE, "BOLD")
        lazy = T("'always unstable' model: 900 / 1000 = 90%", 28, RED)
        g = VGroup(acc, lazy).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(t, DOWN, buff=0.5)
        self.play(FadeIn(acc))
        self.next_slide()
        self.play(FadeIn(lazy))
        self.next_slide(notes="The lazy model finds nothing and still scores 90%. With imbalanced classes "
                              "accuracy hides what matters. Cold call: what number would you want instead?")


class L12_S3_PR(Base):
    def construct(self):
        hd = header("Precision and recall ask different questions")
        self.play(FadeIn(hd))
        t, nums = matrix([60, 40, 30, 870], 30)
        VGroup(t, nums).scale(0.7).next_to(hd, DOWN, buff=0.4)
        self.play(FadeIn(t), FadeIn(nums))
        col = Rectangle(width=t[1][1].width + 0.1, height=2 * t[1][1].height + 0.1, color=ORANGE, stroke_width=7)
        col.move_to(VGroup(t[1][1], t[2][1]))
        row = Rectangle(width=2 * t[1][1].width + 0.1, height=t[1][1].height + 0.1, color=GREEN, stroke_width=7)
        row.move_to(VGroup(t[1][1], t[1][2]))
        p = lines(["Precision = TP / (TP + FP)", "= 60 / 90 = 0.67", "Of those we flagged,", "how many were right?"], 24)
        p[0].set_color(ORANGE)
        r = lines(["Recall = TP / (TP + FN)", "= 60 / 100 = 0.60", "Of the real stable ones,", "how many did we find?"], 24)
        r[0].set_color(GREEN)
        VGroup(p, r).arrange(RIGHT, aligned_edge=UP, buff=1.2).next_to(t, DOWN, buff=0.5)
        self.play(Create(col), FadeIn(p))
        self.next_slide(notes="Precision looks down the 'predicted stable' column.")
        self.play(Create(row), FadeIn(r))
        self.next_slide(notes="Recall looks along the 'truly stable' row.")
        f1 = T("F1 = 2 P R / (P + R) = 0.63", 26, BLUE, "BOLD").to_edge(DOWN, buff=0.4)
        self.play(FadeIn(f1))
        self.next_slide(notes="F1 combines them; it is high only when both are high.")


PROBS = [(0.95, 1), (0.88, 1), (0.81, 1), (0.74, 1), (0.66, 1), (0.55, 1), (0.45, 1), (0.34, 1), (0.12, 1),
         (0.71, 0), (0.52, 0), (0.47, 0), (0.38, 0), (0.31, 0), (0.27, 0), (0.22, 0), (0.15, 0), (0.09, 0),
         (0.06, 0), (0.03, 0)]


def counts(th):
    tp = sum(1 for p, y in PROBS if p >= th and y)
    fp = sum(1 for p, y in PROBS if p >= th and not y)
    fn = sum(1 for p, y in PROBS if p < th and y)
    return tp, fp, fn


class L12_S4_Threshold(Base):
    def construct(self):
        hd = header("Moving the threshold trades one for the other")
        self.play(FadeIn(hd))
        nl = Line(LEFT * 5.2, RIGHT * 5.2, color=GREY, stroke_width=4).shift(UP * 0.6)
        ticks = VGroup(*[VGroup(Line(UP * 0.1, DOWN * 0.1, color=GREY).move_to(nl.point_from_proportion(v)),
                                T(f"{v:g}", 20, GREY).next_to(nl.point_from_proportion(v), DOWN, buff=0.2))
                         for v in [0, 0.25, 0.5, 0.75, 1]])
        lab = T("predicted probability of 'stable'", 22, GREY).next_to(nl, DOWN, buff=0.7)
        self.play(Create(nl), FadeIn(ticks), FadeIn(lab))
        dots = VGroup()
        for i, (p, y) in enumerate(PROBS):
            yoff = 0.35 + 0.3 * (i % 3)
            dots.add(Dot(nl.point_from_proportion(p) + UP * yoff, radius=0.1, color=GREEN if y else RED))
        key = VGroup(T("stable (DFT)", 22, GREEN), T("unstable (DFT)", 22, RED)).arrange(RIGHT, buff=0.6)
        key.next_to(hd, DOWN, buff=0.3).align_to(hd, LEFT)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.04), FadeIn(key))
        self.next_slide(notes="The same 20 compounds as the worksheet. Everything right of the threshold "
                              "is flagged as stable.")
        stats = None
        bar = None
        for th in [0.5, 0.3, 0.7]:
            x = nl.point_from_proportion(th)
            nb = DashedLine(x + DOWN * 0.3, x + UP * 1.6, color=BLUE, stroke_width=6)
            tp, fp, fn = counts(th)
            ns = lines([f"threshold {th}", f"TP {tp}   FP {fp}   FN {fn}",
                        f"precision {tp / (tp + fp):.2f}   recall {tp / (tp + fn):.2f}"], 26)
            ns[0].set_color(BLUE)
            ns.move_to([0, -2.4, 0])
            if stats is None:
                self.play(Create(nb), FadeIn(ns))
            else:
                self.play(ReplacementTransform(bar, nb), ReplacementTransform(stats, ns))
            bar, stats = nb, ns
            self.next_slide(notes={0.5: "Default threshold: precision 0.75, recall 0.67.",
                                   0.3: "Lower threshold: we catch 8 of 9 stable compounds (recall 0.89) "
                                        "but flag more false alarms (precision 0.62).",
                                   0.7: "Higher threshold: fewer false alarms, many more misses. "
                                        "Which you choose depends on what a miss costs."}[th])


class L12_S5_ROC(Base):
    def construct(self):
        hd = header("The ROC curve: every threshold at once")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 1, 0.25], [0, 1, 0.25], "false positive rate", "true positive rate (recall)",
                        5.0, 5.0, xnum=[0, 0.5, 1], ynum=[0, 0.5, 1])
        VGroup(ax, deco).move_to([-2.0, -0.7, 0])
        self.play(Create(ax), FadeIn(deco))
        ths = sorted({p for p, _ in PROBS} | {1.01, 0.0}, reverse=True)
        P = sum(y for _, y in PROBS); N = len(PROBS) - P
        pts = []
        for th in ths:
            tp, fp, fn = counts(th)
            pts.append((fp / N, tp / P))
        segs = VGroup(*[Line(ax.c2p(*pts[i]), ax.c2p(*pts[i + 1]), color=BLUE, stroke_width=6)
                        for i in range(len(pts) - 1)])
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(1, 1), color=GREY)
        gl = T("random guessing", 20, GREY).move_to(ax.c2p(0.72, 0.55))
        self.play(Create(diag), FadeIn(gl))
        self.play(Create(segs), run_time=2.5)
        auc = 0.0
        for i in range(len(pts) - 1):
            auc += (pts[i + 1][0] - pts[i][0]) * (pts[i + 1][1] + pts[i][1]) / 2
        txt = lines([f"AUC = {auc:.2f}", "1.0 = perfect", "0.5 = guessing", "",
                     "Each point is", "one threshold.", "Pick the one that", "suits the cost", "of a miss."], 22)
        txt[0].set_color(BLUE)
        txt.next_to(ax, RIGHT, buff=0.7)
        self.play(FadeIn(txt))
        self.next_slide(notes="Sweep the threshold from 1 down to 0 and plot recall against the false-positive "
                              "rate. The area under the curve summarises ranking quality over all thresholds, "
                              "but you still have to choose one threshold to use.")


class L12_S6_Bartel(Base):
    def construct(self):
        hd = header("Why stability is hard to classify")
        self.play(FadeIn(hd))
        nl = Line(LEFT * 5, RIGHT * 5, color=GREY, stroke_width=4).shift(UP * 0.4)
        zero = Line(UP * 0.4, DOWN * 0.4, color=INK, stroke_width=5).move_to(nl.get_center())
        l1 = T("energy above hull (eV/atom)", 22, GREY).next_to(nl, DOWN, buff=0.6)
        lt = T("stable", 24, GREEN).next_to(nl.get_left(), UP, buff=0.3).shift(RIGHT * 1.5)
        rt = T("unstable", 24, RED).next_to(nl.get_right(), UP, buff=0.3).shift(LEFT * 1.5)
        self.play(Create(nl), Create(zero), FadeIn(l1), FadeIn(lt), FadeIn(rt))
        d = Dot(nl.get_center() + RIGHT * 0.5, radius=0.13, color=BLUE)
        err = Rectangle(width=2.4, height=0.5, color=ORANGE, fill_color=ORANGE, fill_opacity=0.25).move_to(d)
        el = T("model error band (about 0.1 eV/atom)", 22, ORANGE).next_to(err, UP, buff=0.5)
        self.play(FadeIn(d), FadeIn(err), FadeIn(el))
        msg = lines(["Many compounds sit within 0.1 eV/atom of the hull.",
                     "A small energy error flips the label.",
                     "Low formation-energy MAE does not mean good stability calls",
                     "(Bartel et al., npj Comput. Mater. 2020)."], 24)
        msg.to_edge(DOWN, buff=0.7)
        self.play(FadeIn(msg))
        self.next_slide(notes="Your DFT edge: hull distances are small differences between large formation "
                              "energies. Judge stability models with precision and recall on the stability "
                              "label, not only with energy MAE. Matbench Discovery (week 15) does exactly this.")


class L12_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Write the confusion matrix first",
                   "Precision: flagged and right; recall: found of the real ones",
                   "Pick the threshold from the cost of a miss vs a false alarm"],
                  "build a confusion matrix and choose a threshold",
                  "decision trees, which draw boxes instead of lines")
