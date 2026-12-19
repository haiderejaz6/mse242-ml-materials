"""MSE-242 Week 8 decks: Lecture 15 (leakage), Lecture 16 (hyperparameters and benchmarks)."""
from mse242 import *
from manim import ReplacementTransform, SurroundingRectangle, CurvedArrow


# =============================== Lecture 15 ===============================
class L15_S1_Title(Base):
    def construct(self):
        self.title("Fair Comparisons", "and Data Leakage", 15, 8,
                   "A model that looks too good usually is. Today: how test information sneaks into training, "
                   "and how to stop it.")


class L15_S2_Seep(Base):
    def construct(self):
        hd = header("Leakage: the test set whispers to the model")
        self.play(FadeIn(hd))
        tr = card("training data\n80%", 6.0, 2.2, size=30)
        te = card("test data\n20%", 2.6, 2.2, fill=PALE, stroke=ORANGE, size=30)
        g = VGroup(tr, te).arrange(RIGHT, buff=0.6).shift(UP * 0.4)
        wall = Line(UP * 1.4, DOWN * 1.4, color=INK, stroke_width=8).move_to(
            (tr.get_right() + te.get_left()) / 2)
        self.play(FadeIn(tr), FadeIn(te), Create(wall))
        self.next_slide(notes="The rule: the model may never see anything from the test set until the final score.")
        drops = VGroup(*[Dot(te.get_left() + RIGHT * 0.3 + UP * (0.6 - 0.4 * i), radius=0.09, color=ORANGE)
                         for i in range(4)])
        self.play(FadeIn(drops))
        self.play(*[d.animate.shift(LEFT * (2.0 + 0.4 * i)) for i, d in enumerate(drops)], run_time=2)
        msg = lines(["Any path from test to training makes the score too good:",
                     "scaling on all data, duplicates, related compounds,",
                     "or a feature that secretly contains the answer."], 26)
        msg.to_edge(DOWN, buff=0.7)
        self.play(FadeIn(msg))
        self.next_slide(notes="Leaks rarely look like cheating. They are ordinary preprocessing steps done "
                              "in the wrong order.")


class L15_S3_Leaks(Base):
    def construct(self):
        hd = header("Four common leaks in materials ML")
        self.play(FadeIn(hd))
        items = [("1  Preprocessing", "scaler or feature selection fitted on all rows", "fit inside a Pipeline"),
                 ("2  Duplicates, polymorphs", "rutile in train, anatase in test", "deduplicate or group by formula"),
                 ("3  Chemical families", "Fe2O3 in train, Fe3O4 in test", "group k-fold by chemical system"),
                 ("4  Target in a feature", "a descriptor computed from the property", "ask: will I have it for new materials?")]
        rows = VGroup()
        for name, ex, fix in items:
            r = VGroup(T(name, 26, BLUE, "BOLD"), T(ex, 22, INK), T("fix: " + fix, 22, GREEN)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            rows.add(r)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        under(rows, hd, 0.4)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.3))
            self.next_slide()


class L15_S4_Pipeline(Base):
    def construct(self):
        hd = header("A Pipeline keeps every step inside the fold")
        self.play(FadeIn(hd))
        folds = VGroup(*[Rectangle(width=1.8, height=0.7, fill_color=LIGHT if i else PALE, fill_opacity=1,
                                   stroke_color=BLUE if i else ORANGE, stroke_width=3) for i in range(5)])
        folds.arrange(RIGHT, buff=0.1)
        lab = VGroup(*[T("test" if i == 0 else "train", 20, ORANGE if i == 0 else BLUE).move_to(f) for i, f in enumerate(folds)])
        VGroup(folds, lab).next_to(hd, DOWN, buff=0.6)
        self.play(FadeIn(folds), FadeIn(lab))
        boxes, arrows = flow(["StandardScaler", "model"], 3.0, 1.0, 26, 0.9)
        pipe = SurroundingRectangle(boxes, color=GREEN, buff=0.3, stroke_width=5)
        pl = T("Pipeline", 24, GREEN, "BOLD").next_to(pipe, UP, buff=0.1).align_to(pipe, LEFT)
        VGroup(boxes, arrows, pipe, pl).move_to([0, -0.4, 0])
        self.play(FadeIn(boxes), FadeIn(arrows), Create(pipe), FadeIn(pl))
        a1 = Arrow(VGroup(*folds[1:]).get_bottom(), pipe.get_top() + LEFT * 0.5, color=BLUE, stroke_width=5, buff=0.1)
        a1l = T("fit on training folds only", 22, BLUE).next_to(a1, RIGHT, buff=0.1)
        self.play(GrowArrow(a1), FadeIn(a1l))
        code = T("cross_val_score(make_pipeline(StandardScaler(), Ridge()), X, y, cv=5)", 22, INK)
        code.to_edge(DOWN, buff=0.8)
        self.play(FadeIn(code))
        self.next_slide(notes="Inside each fold the scaler learns means and spreads from the training folds "
                              "only, then transforms the test fold with them. One line of sklearn does it right.")


class L15_S5_Group(Base):
    def construct(self):
        hd = header("Random split vs group split")
        self.play(FadeIn(hd))
        fams = [("Fe-O", BLUE), ("Ti-O", GREEN), ("Ga-As", ORANGE), ("Na-Cl", RED)]
        def grid(assign):
            g = VGroup()
            for i, (n, c) in enumerate(fams):
                row = VGroup(*[Square(0.45, fill_color=c, fill_opacity=0.85 if assign(i, j) else 0.15,
                                      stroke_color=c, stroke_width=2) for j in range(5)]).arrange(RIGHT, buff=0.08)
                g.add(VGroup(T(n, 20, c).next_to(row, LEFT, buff=0.2), row))
            g.arrange(DOWN, buff=0.15, aligned_edge=RIGHT)
            return g
        rng = np.random.default_rng(1)
        mask = rng.random((4, 5)) < 0.25
        g1 = grid(lambda i, j: mask[i, j])
        g2 = grid(lambda i, j: i == 2)
        t1 = T("random split", 24, INK, "BOLD")
        t2 = T("group split: Ga-As held out", 24, INK, "BOLD")
        c1 = VGroup(t1, g1).arrange(DOWN, buff=0.3)
        c2 = VGroup(t2, g2).arrange(DOWN, buff=0.3)
        VGroup(c1, c2).arrange(RIGHT, buff=1.0).next_to(hd, DOWN, buff=0.5)
        key = T("dark = test,  pale = train", 20, GREY).next_to(VGroup(c1, c2), DOWN, buff=0.3)
        self.play(FadeIn(c1), FadeIn(key))
        self.next_slide(notes="A random split puts relatives of every test compound in training: easy interpolation.")
        self.play(FadeIn(c2))
        msg = T("Claims about new chemistry need GroupKFold (groups = chemical system).", 24, BLUE).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(msg))
        self.next_slide(notes="Expect a worse score with grouping. That worse score is the honest one for discovery.")


class L15_S6_Baseline(Base):
    def construct(self):
        hd = header("Always show a baseline")
        self.play(FadeIn(hd))
        data = [("predict the mean", 1.10, GREY), ("one-feature linear", 0.80, ORANGE), ("random forest", 0.42, BLUE)]
        bars = VGroup()
        for n, v, c in data:
            r = Rectangle(width=v * 4.5, height=0.7, fill_color=c, fill_opacity=1, stroke_width=0)
            l = T(n, 24).next_to(r, LEFT, buff=0.3)
            vl = T(f"{v:.2f} eV", 24, c, "BOLD").next_to(r, RIGHT, buff=0.2)
            bars.add(VGroup(l, r, vl))
        bars.arrange(DOWN, buff=0.4)
        for b in bars:
            b[1].align_to(bars[0][1], LEFT); b[0].next_to(b[1], LEFT, buff=0.3); b[2].next_to(b[1], RIGHT, buff=0.2)
        bars.move_to([0.3, 0.3, 0])
        cap = T("test MAE, experimental band gap", 22, GREY).next_to(bars, UP, buff=0.4)
        self.play(FadeIn(cap), LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.4))
        msg = T("\"The forest halves the error of a one-feature model.\"", 26, BLUE).to_edge(DOWN, buff=0.9)
        self.play(FadeIn(msg))
        self.next_slide(notes="A number without a baseline means nothing. If a complex model barely beats the "
                              "mean, say so.")


class L15_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Split first; fit every step on training data only",
                   "Group related compounds when you claim discovery",
                   "Report a baseline next to every score"],
                  "find the leak in four workflows",
                  "tuning hyperparameters and public benchmarks")


# =============================== Lecture 16 ===============================
class L16_S1_Title(Base):
    def construct(self):
        self.title("Hyperparameters", "and Benchmarks", 16, 8,
                   "How to tune a model without fooling yourself, and how to compare with published work.")


class L16_S2_Kinds(Base):
    def construct(self):
        hd = header("Learned vs chosen")
        self.play(FadeIn(hd))
        left = VGroup(T("Parameters", 30, BLUE, "BOLD"), T("learned from data", 22, GREY),
                      bullets(["weights of a linear model", "split thresholds in a tree", "weights of a network"], 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        right = VGroup(T("Hyperparameters", 30, ORANGE, "BOLD"), T("set before training", 22, GREY),
                       bullets(["alpha in ridge or lasso", "max_depth, number of trees", "k in kNN, learning rate"], 24, dot=ORANGE)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        VGroup(left, right).arrange(RIGHT, buff=1.2, aligned_edge=UP).next_to(hd, DOWN, buff=0.6)
        self.play(FadeIn(left))
        self.play(FadeIn(right))
        msg = T("Choose hyperparameters with cross-validation, never with the test set.", 26, RED).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(msg))
        self.next_slide()


class L16_S3_Grid(Base):
    def construct(self):
        hd = header("Grid search vs random search")
        self.play(FadeIn(hd))
        depths = ["3", "6", "12", "None"]; trees = ["50", "200"]
        scores = [[0.62, 0.61], [0.48, 0.46], [0.45, 0.43], [0.47, 0.44]]
        cells = VGroup()
        for i, d in enumerate(depths):
            for j, t in enumerate(trees):
                v = scores[i][j]
                sq = Square(1.0, fill_color=BLUE, fill_opacity=0.15 + 0.85 * (0.62 - v) / 0.19, stroke_color=GREY)
                sq.move_to([j * 1.0, -i * 1.0, 0])
                cells.add(VGroup(sq, T(f"{v:.2f}", 20, INK if v > 0.5 else "#FFFFFF").move_to(sq)))
        xl = VGroup(*[T(t, 20, GREY).next_to(cells[j], UP, buff=0.15) for j, t in enumerate(trees)])
        yl = VGroup(*[T(d, 20, GREY).next_to(cells[2 * i], LEFT, buff=0.15) for i, d in enumerate(depths)])
        g = VGroup(cells, xl, yl, T("n_estimators", 20, GREY).next_to(xl, UP, buff=0.1),
                   T("max_depth", 20, GREY).rotate(np.pi / 2).next_to(yl, LEFT, buff=0.2))
        g.move_to([-3.0, -0.9, 0])
        self.play(FadeIn(g))
        best = SurroundingRectangle(cells[5], color=RED, stroke_width=6, buff=0.02)
        self.play(Create(best))
        info = lines(["8 settings x 5 folds = 40 fits", "CV MAE (eV), darker = better", "best: depth 12, 200 trees"], 24)
        info.move_to([2.6, 1.4, 0])
        self.play(FadeIn(info))
        self.next_slide(notes="Grid search tries every combination with cross-validation. Illustrative numbers.")
        ax = Square(3.0, stroke_color=GREY).move_to([2.6, -1.4, 0])
        rng = np.random.default_rng(3)
        pts = VGroup(*[Dot(ax.get_corner(DOWN + LEFT) + RIGHT * 3 * a + UP * 3 * b, radius=0.08, color=ORANGE)
                       for a, b in rng.random((8, 2))])
        rl = T("random search: 8 settings, 8 depths", 20, ORANGE).next_to(ax, DOWN, buff=0.15)
        self.play(Create(ax), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.1), FadeIn(rl))
        self.next_slide(notes="Random search samples combinations. When only one or two hyperparameters matter, "
                              "it explores them more finely for the same cost.")


class L16_S4_Split(Base):
    def construct(self):
        hd = header("Train, validate, test: three jobs")
        self.play(FadeIn(hd))
        parts = [("train", 5.0, LIGHT, BLUE), ("validate", 1.6, "#E3F1E4", GREEN), ("test", 1.6, PALE, ORANGE)]
        bar = VGroup(*[card(n, w, 1.0, fill=f, stroke=c, size=26) for n, w, f, c in parts]).arrange(RIGHT, buff=0.05)
        bar.next_to(hd, DOWN, buff=0.7)
        self.play(FadeIn(bar))
        roles = lines(["train: learn parameters", "validate (or CV folds): choose hyperparameters",
                       "test: touched once, at the end, for the honest score"], 26)
        roles.next_to(bar, DOWN, buff=0.6).align_to(bar, LEFT)
        self.play(FadeIn(roles))
        self.next_slide(notes="The best CV score from a search is optimistic, because we picked the maximum of "
                              "many noisy scores. Only the untouched test set, or nested CV, is honest.")
        nest = lines(["Nested CV: an inner CV loop tunes, an outer loop scores.",
                      "Matbench uses nested 5-fold CV for every task."], 24, BLUE)
        nest.to_edge(DOWN, buff=0.8)
        self.play(FadeIn(nest))
        self.next_slide()


class L16_S5_Bench(Base):
    def construct(self):
        hd = header("Benchmarks: same data, same splits, same metric")
        self.play(FadeIn(hd))
        boxes, arrows = flow(["fixed dataset", "fixed folds", "fixed metric", "leaderboard"], 2.1, 1.0, 22, 0.35)
        boxes[3][0].set_fill(PALE); boxes[3][0].set_stroke(ORANGE)
        VGroup(boxes, arrows).next_to(hd, DOWN, buff=0.7)
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.3), FadeIn(arrows))
        info = bullets(["Matbench: 13 materials tasks, from 312 steels to 132,000 DFT entries",
                        "matbench_expt_gap: 4,604 measured band gaps (our week 1 data)",
                        "Your score on a different split is not comparable",
                        "Report: dataset and version, split, baseline, metric with spread, search space"], 24)
        info.next_to(VGroup(boxes, arrows), DOWN, buff=0.7)
        self.play(LaggedStart(*[FadeIn(i) for i in info], lag_ratio=0.3))
        self.next_slide(notes="Dunn et al. 2020. Show the live leaderboard page if the classroom has internet.")


class L16_S6_Project(Base):
    def construct(self):
        hd = header("Mini-project 1")
        self.play(FadeIn(hd))
        c = card("Predict yield strength (matbench_steels)\nand beat a baseline, fairly", FW - 1.2, 1.6, size=30, fill=PALE, stroke=ORANGE)
        under(c, hd, 0.5)
        self.play(FadeIn(c))
        steps = bullets(["a baseline and two candidate models",
                         "5-fold CV inside the training set, scaling in a Pipeline",
                         "a small hyperparameter search",
                         "one final test score, with mean and spread from CV",
                         "one slide: what worked, what did not, and why"], 26)
        steps.next_to(c, DOWN, buff=0.5).align_to(c, LEFT)
        self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.3))
        self.next_slide(notes="The lab assistant runs the project in the lab hours; today's worksheet is the plan.")


class L16_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Hyperparameters are chosen by CV, never by the test set",
                   "The winning CV score is optimistic: keep a final test",
                   "Benchmarks fix data, splits and metric so results compare"],
                  "design a fair comparison for mini-project 1",
                  "after the mid-terms: learning without labels")
