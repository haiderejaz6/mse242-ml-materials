"""MSE-242 Lecture 15: fair comparisons and data leakage, as a concept explainer.

Every number on screen is computed while the deck renders, from the course's own band-gap data.

    ./build_deck.sh l15_explainer.py L15_Leakage L15_Leakage
"""
import warnings

from manim import Brace, SurroundingRectangle

from bandgap_data import load
from explainer import *
from explainer import Explainer

warnings.filterwarnings("ignore")


def hbars(rows, unit=4.6, h=0.5, size=24, hidden=()):
    """Horizontal bars from (label, value, colour, text). Bars listed in hidden show a question mark."""
    g = VGroup()
    for i, (name, v, col, txt) in enumerate(rows):
        bar = Rectangle(width=max(v * unit, 0.03), height=h, fill_color=col, fill_opacity=1, stroke_width=0)
        bar.move_to([0, -i * (h + 0.22), 0], aligned_edge=LEFT)
        val = T(txt, size, col, "BOLD").next_to(bar, RIGHT, buff=0.2)
        q = T("?", size + 6, GREY, "BOLD").move_to([0.2, bar.get_y(), 0])
        lab = T(name, size).next_to([0, bar.get_y(), 0], LEFT, buff=0.25)
        if i in hidden:
            bar.set_opacity(0)
            val.set_opacity(0)
        else:
            q.set_opacity(0)
        g.add(VGroup(lab, bar, val, q))
    return g


def reveal(row):
    return [row[1].animate.set_opacity(1), row[2].animate.set_opacity(1), row[3].animate.set_opacity(0)]


class L15_Leakage(Explainer):
    def construct(self):
        self.ns["np"] = np
        self.ns["X"], self.ns["y"], self.anion = load()
        self.title("Fair Comparisons", "and Data Leakage", 15, 8,
                   "A model that looks too good usually is. Today every number on screen is real: it comes from "
                   "our 4,604 measured band gaps. Three parts: a fair yardstick, then two kinds of leak.")
        self.baselines()
        self.preprocessing()
        self.relatives()
        self.start_slide()
        self.clear_all()
        self.wrap(["Report a baseline next to every score",
                   "Split first; every step that learns goes inside the Pipeline",
                   "New chemistry? Hold out a whole family, not random rows"],
                  "find the leak in four workflows", "tuning hyperparameters and public benchmarks")

    # ------------------------------------------------------------ 1
    def baselines(self):
        self.concept("1  Better than what?", [
            "An error of 0.5 eV means nothing on its own.",
            "A <b>baseline</b> is the score of a model that barely tries.",
            "The honest question is how far you got <b>below the baseline</b>.",
        ], notes="Ask first: is a mean absolute error of 0.5 eV good? Take two answers. The right reply is "
                 "'compared to what?'")

        def split_bar():
            tr = card("training rows: 3,683", 7.2, 0.9, size=26)
            te = card("test: 921", 2.0, 0.9, fill=PALE, stroke=ORANGE, size=24)
            return VGroup(tr, te).arrange(RIGHT, buff=0.15)

        self.chunk('''
            from sklearn.model_selection import (
                KFold, cross_val_score, train_test_split)
            X_tr, X_te, y_tr, y_te = train_test_split(
                X, y, test_size=0.2, random_state=0)
            print(X.shape, len(X_tr), len(X_te))
        ''', visual=split_bar, notes="Same data as weeks 1, 3 and 5: 4,604 measured gaps, 132 Magpie features. The orange "
                                     "part is locked away until the final score.")

        def gap_rows(ns):
            return [("predict the mean", ns.get("e_mean", 0), GREY, f"{ns.get('e_mean', 0):.2f} eV"),
                    ("one feature, linear", ns.get("e_one", 0), ORANGE, f"{ns.get('e_one', 0):.2f} eV"),
                    ("random forest", ns.get("e_rf", 0), BLUE, f"{ns.get('e_rf', 0):.2f} eV")]

        def bars(hidden):
            def build():
                g = hbars(gap_rows(self.ns), hidden=hidden)
                return VGroup(T("test MAE, lower is better", 20, GREY).next_to(g, UP, buff=0.2), g)
            return build

        self.chunk('''
            from sklearn.metrics import mean_absolute_error as mae
            e_mean = mae(y_te, [y_tr.mean()] * len(y_te))
            print(round(e_mean, 2))
        ''', visual=bars((0, 1, 2)), after=lambda v: reveal(v[1][0]),
            notes="The laziest model: ignore the compound and always answer with the training mean.",
            answer_notes="1.19 eV. Any model that cannot beat this has learned nothing.")
        self.chunk('''
            from sklearn.linear_model import LinearRegression, Ridge
            en = ["range Electronegativity"]
            line = LinearRegression().fit(X_tr[en], y_tr)
            e_one = mae(y_te, line.predict(X_te[en]))
            print(round(e_one, 2))
        ''', visual=bars((1, 2)), after=lambda v: reveal(v[1][1]),
            notes="Next: one physically sensible feature. A large electronegativity range means ionic bonding.",
            answer_notes="1.09 eV: only slightly better than the mean. Over half the compounds are metals with a gap "
                         "of exactly zero, and a straight line handles that badly.")
        self.chunk('''
            from sklearn.ensemble import RandomForestRegressor
            forest = RandomForestRegressor(100, max_features=0.33,
                                           random_state=0, n_jobs=-1)
            e_rf = mae(y_te, forest.fit(X_tr, y_tr).predict(X_te))
            print(round(e_rf, 2))
        ''', kind="predict", prompt="Mean: 1.19 eV. One feature: 1.09 eV. What will the forest score with all 132 features?",
            visual=bars((2,)), after=lambda v: reveal(v[1][2]),
            notes="Collect three guesses on the board before clicking.",
            answer_notes="0.46 eV, less than half the error of either baseline. That sentence, with all three numbers, is "
                         "what belongs in a report.")

    # ------------------------------------------------------------ 2
    def preprocessing(self):
        self.concept("2  Leak one: a step that saw the test rows", [
            "Leakage: information from the test rows reaches training.",
            "It rarely looks like cheating. It is usually an ordinary step,",
            "done <b>before</b> the split instead of <b>after</b> it.",
        ], notes="Scaling, filling gaps and choosing features all learn something from the rows they see. "
                 "If they see the test rows, the test is no longer a test.")

        def noise():
            rng = np.random.default_rng(1)
            grid = VGroup(*[Square(0.2, fill_color=BLUE, fill_opacity=float(rng.random()) * 0.9, stroke_width=0)
                            for _ in range(8 * 34)]).arrange_in_grid(8, 34, buff=0.03)
            br = Brace(grid, DOWN, color=GREY, buff=0.08)
            return VGroup(grid, br, T("5,000 columns of pure random numbers", 24, GREY).next_to(br, DOWN, buff=0.1),
                          T("100 compounds", 22, GREY).rotate(np.pi / 2).next_to(grid, LEFT, buff=0.15))

        self.chunk('''
            rng = np.random.default_rng(0)
            pick = rng.choice(len(y), 100, replace=False)
            y100 = y.iloc[pick]
            noise = rng.normal(size=(100, 5000))
            print(noise.shape)
        ''', visual=noise,
            notes="An experiment to see a leak clearly. Real band gaps for 100 compounds, but every feature is a random "
                  "number. There is nothing to learn.")

        def r2axis():
            ax = Line(LEFT * 4.2, RIGHT * 4.2, color=GREY, stroke_width=4)
            at = lambda v: ax.get_left() + RIGHT * 8.4 * (v + 1) / 2  # noqa: E731
            g = VGroup(ax)
            for v, s in ((-1, "-1"), (0, "0"), (1, "1")):
                g.add(Line(at(v) + UP * 0.12, at(v) + DOWN * 0.12, color=GREY, stroke_width=4))
                g.add(T(s, 22, GREY).next_to(at(v), DOWN, buff=0.2))
            g.add(T("no better than the mean", 20, GREY).next_to(at(0), DOWN, buff=0.5))
            g.add(T("perfect", 20, GREY).next_to(at(1), DOWN, buff=0.5))
            g.add(T("cross-validated R²", 22, INK).next_to(at(0), UP, buff=0.95))
            g.add(Rectangle(width=0.1, height=0.8, stroke_width=0, fill_opacity=0).next_to(at(0), UP, buff=0))
            return g

        def mark(vis, v, col, label):
            x = vis[0].get_left() + RIGHT * vis[0].width * (v + 1) / 2
            d = Dot(x, radius=0.15, color=col)
            return VGroup(d, T(label, 24, col, "BOLD").next_to(d, UP, buff=0.18))

        def leaky_after(v):
            return [FadeIn(mark(v, self.ns["leaky"], RED, f"leaky: {self.ns['leaky']:.2f}"), scale=1.4)]

        self.chunk('''
            from sklearn.feature_selection import SelectKBest, f_regression
            folds = KFold(5, shuffle=True, random_state=0)
            best = SelectKBest(f_regression, k=20).fit_transform(noise, y100)
            leaky = cross_val_score(Ridge(), best, y100, cv=folds).mean()
            print(round(leaky, 2))
        ''', kind="predict", prompt="Keep the 20 random columns that match the gap best, then cross-validate. What R² do you expect?",
            visual=r2axis, after=leaky_after,
            notes="Most will say zero, because the features are random. Take a vote: below 0, about 0, above 0.3.",
            answer_notes="0.53, from pure noise. The selection step looked at all 100 gaps, including the ones used for "
                         "testing. With 5,000 columns, some match by luck, and we picked exactly those.")

        def both():
            g = r2axis()
            g.add(mark(g, self.ns["leaky"], RED, f"leaky: {self.ns['leaky']:.2f}"))
            return g

        def honest_after(v):
            return [FadeIn(mark(v, self.ns["honest"], GREEN, f"honest: {self.ns['honest']:.2f}"), scale=1.4)]

        self.chunk('''
            from sklearn.pipeline import make_pipeline
            pipe = make_pipeline(SelectKBest(f_regression, k=20), Ridge())
            honest = cross_val_score(pipe, noise, y100, cv=folds).mean()
            print(round(honest, 2))
        ''', visual=both, after=honest_after,
            notes="Same steps, same data. The only change: selection now happens inside the Pipeline, so each fold "
                  "chooses its columns from its own training rows.",
            answer_notes="-0.42: worse than predicting the mean, which is the truth about random features.")
        self.pipeline_picture()

        def scale_after(v):
            t = lines(["No difference here. Not every leak", "is loud, so do not rely on spotting it."], 24, BLUE)
            return [FadeIn(t.move_to(self.out_box.get_right() + LEFT * 0.4, aligned_edge=RIGHT))]

        self.chunk('''
            from sklearn.neighbors import KNeighborsRegressor
            from sklearn.preprocessing import StandardScaler
            Z = StandardScaler().fit_transform(X)
            Z_tr, Z_te = Z[X_tr.index], Z[X_te.index]
            knn = KNeighborsRegressor().fit(Z_tr, y_tr)
            safe = make_pipeline(StandardScaler(), KNeighborsRegressor())
            print("leaky", round(mae(y_te, knn.predict(Z_te)), 2))
            print("safe ", round(mae(y_te, safe.fit(X_tr, y_tr).predict(X_te)), 2))
        ''', kind="predict", prompt="Scaling before the split is also a leak. How much does it flatter kNN on our data?",
            after=scale_after,
            notes="Vote: a lot, a little, or nothing measurable.",
            answer_notes="Nothing measurable: 0.57 both ways. With 4,604 rows, the mean and spread hardly change when the "
                         "test rows are included. It is still wrong, and on 50 rows it can matter. The Pipeline costs "
                         "nothing, so use it always.")

    def pipeline_picture(self):
        self.fresh("Walk through one fold. The orange fold only ever meets steps that are already fitted. "
                   "Cold call: which box learned something from the data? Answer: both.")
        folds = VGroup(*[card("test" if i == 0 else "train", 1.8, 0.75, size=22,
                              fill=PALE if i == 0 else LIGHT, stroke=ORANGE if i == 0 else BLUE)
                         for i in range(5)]).arrange(RIGHT, buff=0.1).move_to([0, 2.0, 0])
        boxes, arrows = flow(["choose 20\ncolumns", "Ridge"], 2.9, 1.2, 26, 0.9)
        VGroup(boxes, arrows).move_to([0.9, -0.5, 0])
        pipe = SurroundingRectangle(boxes, color=GREEN, buff=0.3, stroke_width=5)
        lab = T("Pipeline", 24, GREEN, "BOLD").next_to(pipe, UP, buff=0.12).align_to(pipe, LEFT)
        self.play(FadeIn(folds), FadeIn(boxes), FadeIn(arrows), Create(pipe), FadeIn(lab), run_time=0.8)
        fit = Arrow(folds[2].get_bottom(), [folds[2].get_x(), pipe.get_top()[1], 0], color=BLUE, stroke_width=6, buff=0.1)
        fl = T("1. fit on the training folds", 24, BLUE).next_to(fit, RIGHT, buff=0.2)
        self.play(GrowArrow(fit), FadeIn(fl))
        self.next_slide()
        down = Line(folds[0].get_bottom(), [folds[0].get_x(), -0.5, 0], color=ORANGE, stroke_width=6)
        into = Arrow([folds[0].get_x(), -0.5, 0], pipe.get_left(), color=ORANGE, stroke_width=6, buff=0.05)
        out = T("2. the test fold only passes through; nothing is refitted", 24, ORANGE).move_to([0, -2.4, 0])
        self.play(Create(down), GrowArrow(into), FadeIn(out))

    # ------------------------------------------------------------ 3
    def relatives(self):
        self.concept("3  Leak two: relatives on both sides", [
            "Materials come in families: oxides, sulfides, selenides.",
            "A random split puts relatives of every test compound in training.",
            "To claim <b>new chemistry</b>, hold out a <b>whole family</b>.",
        ], notes="This leak is not in the code. It is in how the rows relate to each other. GroupKFold in sklearn does "
                 "this for every family in turn; here we do one family by hand.")

        fams = [("O", "oxides", BLUE), ("S", "sulfides", ORANGE), ("Se", "selenides", GREEN), ("Te", "tellurides", RED)]

        def grid(test):
            g = VGroup()
            for i, (sym, name, col) in enumerate(fams):
                n = int((self.anion == sym).sum())
                row = VGroup(*[Square(0.34, fill_color=col, fill_opacity=0.95 if test(i, j) else 0.15, stroke_color=col,
                                      stroke_width=2) for j in range(max(2, round(n / 100)))]).arrange(RIGHT, buff=0.06)
                row.move_to([0, -0.47 * i, 0], aligned_edge=LEFT)
                g.add(VGroup(T(name, 20, col).next_to([0, -0.47 * i, 0], LEFT, buff=0.15), row))
            return g

        def two_grids():
            mask = np.random.default_rng(4).random((4, 12)) < 0.2
            a, b = grid(lambda i, j: mask[i, j]), grid(lambda i, j: i == 0)
            a = VGroup(T("random split", 24, INK, "BOLD").next_to(a, UP, buff=0.2), a)
            b = VGroup(T("oxides held out", 24, INK, "BOLD").next_to(b, UP, buff=0.2), b)
            g = VGroup(a, b).arrange(RIGHT, buff=0.7)
            return VGroup(g, T("dark = test, pale = training, one square = about 100 compounds", 20, GREY)
                          .next_to(g, DOWN, buff=0.2))

        self.ns["anion"] = self.anion
        self.chunk('''
            from sklearn.model_selection import cross_val_predict
            oxide = anion == "O"
            seen = cross_val_predict(forest, X, y, cv=folds)
            e_seen = mae(y[oxide], seen[oxide])
            print(oxide.sum(), "oxides, MAE", round(e_seen, 2))
        ''', visual=two_grids, notes="First the random split on the left. Each oxide is predicted by a forest that has seen "
                                     "about 800 other oxides.",
            answer_notes="0.88 eV on the 1,048 oxides. Oxides have wide gaps, so they are harder than the average compound.")

        def ox_bars():
            e0 = float((self.ns["y"][self.anion == "O"] - self.ns["y"][self.anion != "O"].mean()).abs().mean())
            rows = [("random split", self.ns["e_seen"], BLUE, f"{self.ns['e_seen']:.2f} eV"),
                    ("oxides held out", self.ns["e_new"], RED, f"{self.ns['e_new']:.2f} eV"),
                    ("predict the mean", e0, GREY, f"{e0:.2f} eV")]
            g = hbars(rows, unit=3.4, hidden=(1,))
            return VGroup(T("MAE on the same 1,048 oxides", 20, GREY).next_to(g, UP, buff=0.2), g)

        self.chunk('''
            forest.fit(X[~oxide], y[~oxide])
            e_new = mae(y[oxide], forest.predict(X[oxide]))
            print(round(e_new, 2))
        ''', kind="predict", prompt="Now train without a single oxide, then predict all the oxides. What happens to the error?",
            visual=ox_bars, after=lambda v: reveal(v[1][1]),
            notes="Same model, same test compounds. Only the training set changes. Ask for a number, not just 'worse'.",
            answer_notes="1.47 eV, close to the 1.63 eV you get by predicting the mean gap of the training compounds. "
                         "The forest cannot reach gaps it never saw (lecture 14: forests cannot extrapolate). The worse "
                         "number is the honest one if you plan to discover a new family.")

        def refr():
            return VGroup(card("formula", 2.4, 0.9, size=24), card("refractive index\n(measured)", 3.2, 0.9, fill=PALE,
                                                                  stroke=ORANGE, size=22),
                          card("model", 1.8, 0.9, size=24), card("band gap", 2.0, 0.9, size=24)).arrange(RIGHT, buff=0.25)

        def refr_reveal(v):
            ans = bullets(["Index and gap are tightly linked, so the score will look superb",
                           "To measure the index you must first make the compound",
                           "For a compound not made yet, the feature does not exist",
                           "Ask of every feature: will I have it at prediction time?"], 26)
            ans.next_to(v, DOWN, buff=0.6).set_x(0)
            self.play(v[1][0].animate.set_stroke(RED, 7), LaggedStart(*[FadeIn(a) for a in ans], lag_ratio=0.3),
                      run_time=1.5)

        self.question("tps", "A colleague adds the measured refractive index as a feature and the error drops sharply.\n"
                             "They want to screen compounds nobody has made. Do you trust the score?",
                      refr, refr_reveal, notes="One minute alone, one minute in pairs, then cold-call two pairs.",
                      answer_notes="Not for this purpose. Moss's rule ties refractive index to band gap, so the feature "
                                   "nearly contains the answer. It is fine for filling gaps in data on compounds you already "
                                   "have. Worksheet workflow D asks a related question.")
