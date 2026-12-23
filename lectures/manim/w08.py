"""MSE-242 Week 8 deck: Lecture 16 (hyperparameters and benchmarks). Lecture 15 is l15_explainer.py."""
from mse242 import *
from manim import ReplacementTransform, SurroundingRectangle, CurvedArrow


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
