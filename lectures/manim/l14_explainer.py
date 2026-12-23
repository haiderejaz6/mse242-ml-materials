"""MSE-242 Lecture 14: random forests, as a concept explainer (312 real steels)."""
import warnings

from explainer import *
from explainer import Explainer
from steels_data import load
from w07 import L14_S3_Bootstrap

warnings.filterwarnings("ignore")


class L14_Forests(Explainer):
    def construct(self):
        self.ns["X"], self.ns["y"] = load()
        self.ns.update(np=np)
        self.title("Random Forests:", "Many Trees Vote", 14, 7,
                   "One tree is unstable: change a few rows and you get a different tree. Today we turn that weakness into a "
                   "strength, on 312 real high-strength steels.")
        self.average()
        self.spread()
        self.importance()
        self.limits()
        self.closing(["Bootstrap + random features + averaging = random forest",
                      "The trees' spread is a rough, free uncertainty",
                      "Use permutation importance; forests cannot extrapolate"],
                     "average votes, find out-of-bag rows, read importances", "comparing models fairly, and data leakage")

    # ------------------------------------------------------------ 1
    def average(self):
        self.concept("1  Average many wobbly trees", [
            "One deep tree memorises its training rows.",
            "Give it slightly different rows and it changes its mind.",
            "Train many trees on different rows and <b>average</b> them.",
        ], notes="Link to lecture 13: deep trees overfit. The errors of different trees partly cancel when averaged.")

        def split():
            return VGroup(card("249 steels for training", 6.8, 0.8, size=24),
                          card("63 for testing", 2.4, 0.8, fill=PALE, stroke=ORANGE, size=24)).arrange(RIGHT, buff=0.15)

        self.chunk('''
            from sklearn.model_selection import train_test_split
            X_tr, X_te, y_tr, y_te = train_test_split(
                X, y, test_size=0.2, random_state=0)
            print(X.shape[1], "elements for", len(X), "steels")
            print("strength:", y.min().round(), "to", y.max().round(), "MPa")
        ''', visual=split, notes="matbench_steels: composition in weight percent and measured yield strength.",
            answer_notes="Mostly maraging steels: very low carbon, a lot of nickel, cobalt and chromium. Keep that in mind "
                         "for the last part.")

        def axis():
            return plot([60, 200, 20], [0, 1, 1], "test MAE (MPa)", "", xnum=[80, 120, 160, 200], w=8.4, h=0.8)

        def dots(v):
            return [LaggedStart(*[FadeIn(Dot(v.ax.c2p(e, 0.5), radius=0.13, color=ORANGE), scale=2)
                                  for e in self.ns["errors"]], lag_ratio=0.25)]

        self.chunk('''
            from sklearn.metrics import mean_absolute_error as mae
            from sklearn.tree import DecisionTreeRegressor
            errors = []
            for seed in range(6):
                rows = X_tr.sample(frac=1, replace=True, random_state=seed)
                tree = DecisionTreeRegressor(random_state=seed)
                tree.fit(rows, y_tr[rows.index])
                errors.append(mae(y_te, tree.predict(X_te)))
            print([round(e) for e in errors])
        ''', visual=axis, after=dots, gap=0.25,
            notes="Six trees. Each one trains on 249 rows drawn at random with replacement, so each sees a slightly "
                  "different data set.",
            answer_notes="From about 100 to 170 MPa. Which tree you happen to train matters a lot.")

        def sizes():
            g = plot([0, 6, 1], [60, 180, 40], " ", "test MAE", xnum=[1], ynum=[60, 100, 140, 180], w=7.6, h=1.8)
            g[1][0][0].set_opacity(0)
            g.add(*[T(str(n), 18, GREY).next_to(g.ax.c2p(i, 60), DOWN, buff=0.12) for i, n in enumerate([1, 3, 10, 30, 100, 300])],
                  T("number of trees", 20, GREY).next_to(g.ax.c2p(2.5, 60), DOWN, buff=0.42))
            return g

        def sizes_after(v):
            e = self.ns["by_size"]
            return [Create(polyline(v.ax, range(6), e, BLUE)),
                    FadeIn(VGroup(*[Dot(v.ax.c2p(i, x), radius=0.09, color=BLUE) for i, x in enumerate(e)]))]

        self.chunk('''
            from sklearn.ensemble import RandomForestRegressor
            by_size = []
            for n in [1, 3, 10, 30, 100, 300]:
                forest = RandomForestRegressor(n, max_features=0.5,
                                               random_state=0)
                forest.fit(X_tr, y_tr)
                by_size.append(mae(y_te, forest.predict(X_te)))
            print([round(e) for e in by_size])
        ''', kind="predict", prompt="Now average 1, 3, 10, ... 300 trees. Where does the error end up, and does it ever get worse?",
            visual=sizes, after=sizes_after, gap=0.25, notes="Ask for a sketch of the curve in the air.",
            answer_notes="One or three trees are still a matter of luck. Then it drops and levels off just above 80 MPa. More trees do not overfit; they only cost time.")
        self.embed(L14_S3_Bootstrap)
        self.chunk('''
            draw = np.random.default_rng(0).integers(0, 249, 249)
            print(f"{len(np.unique(draw)) / 249:.0%} of the rows were drawn")
        ''', kind="predict", title="1  Average many wobbly trees",
            prompt="Draw 249 times from 249 steels, with replacement. What share of the steels gets drawn at least once?",
            notes="Same game as the last slide, with real numbers.",
            answer_notes="Close to 63% on average (1 - 1/e). The other third is out of bag: a free test set for that tree.")
        self.chunk('''
            forest = RandomForestRegressor(300, max_features=0.5,
                                           oob_score=True, random_state=0)
            forest.fit(X_tr, y_tr)
            print("out-of-bag MAE", round(mae(y_tr, forest.oob_prediction_)))
            print("test MAE      ", round(mae(y_te, forest.predict(X_te))))
        ''', notes="oob_prediction_: each steel is predicted only by the trees that never saw it.",
            answer_notes="97 against 82 MPa. Out-of-bag gives an honest estimate without giving up any "
                         "training rows.")

    # ------------------------------------------------------------ 2
    def spread(self):
        self.concept("2  Disagreement is information", [
            "The forest predicts the <b>average</b> of its trees.",
            "When the trees agree, the prediction is usually safer.",
            "When they argue, be careful.",
        ], notes="This spread returns in lecture 29, where it decides which experiment to do next.")

        def line():
            return plot([800, 2600, 200], [0, 1, 1], "predicted yield strength (MPa)", "", xnum=[1000, 1400, 1800, 2200, 2600], w=8.6, h=1.2)

        def votes(row, col, y):
            def after(v):
                t = self.ns["votes"][:, row]
                m, s = t.mean(), t.std()
                band = Rectangle(width=v.ax.c2p(m + s, 0)[0] - v.ax.c2p(m - s, 0)[0], height=0.5, fill_color=col, fill_opacity=0.15,
                                 stroke_width=0).move_to(v.ax.c2p(m, y))
                ds = VGroup(*[Dot(v.ax.c2p(x, y), radius=0.07, color=col, fill_opacity=0.6) for x in t[:40]])
                return [FadeIn(band), FadeIn(ds)]
            return after

        def pick(v):
            sd = self.ns["votes"].std(axis=0)
            a, b = self.ns["calm"], self.ns["unsure"]
            return votes(a, BLUE, 0.8)(v) + votes(b, RED, 0.3)(v)

        self.chunk('''
            votes = np.array([t.predict(X_te.values) for t in forest.estimators_])
            std = votes.std(axis=0)
            calm, unsure = std.argmin(), std.argmax()
            for i in [calm, unsure]:
                print(round(votes[:, i].mean()), "±", round(std[i]), "MPa")
        ''', visual=line, after=pick, notes="Two test steels: the one the trees agree on most, and the one they argue about most.",
            answer_notes="Blue: the trees agree. Red: the trees disagree by hundreds of MPa. The same forest, two very different "
                         "levels of confidence.")

        def halves():
            e = np.abs(self.ns["votes"].mean(axis=0) - self.ns["y_te"].to_numpy())
            q = self.ns["std"] < np.median(self.ns["std"])
            return hbars([("trees agree", e[q].mean(), BLUE, f"{e[q].mean():.0f} MPa"),
                          ("trees disagree", e[~q].mean(), RED, f"{e[~q].mean():.0f} MPa")], unit=0.045, hidden=(0, 1))

        self.chunk('''
            miss = np.abs(votes.mean(axis=0) - y_te)
            agree = std < np.median(std)
            print("agree:   ", round(miss[agree].mean()), "MPa")
            print("disagree:", round(miss[~agree].mean()), "MPa")
        ''', kind="predict", prompt="Split the test steels into two halves by spread. Is the real error larger where the trees disagree?",
            visual=halves, after=lambda v: reveal(v[0]) + reveal(v[1]),
            notes="This checks whether the spread means anything.",
            answer_notes="About 55 against 109 MPa: twice the error. The spread is not an exact error bar, but it is a useful warning.")

    # ------------------------------------------------------------ 3
    def importance(self):
        self.concept("3  Which element matters? Shuffle and see", [
            "Take one column of the test set and <b>shuffle</b> it.",
            "If the score collapses, the model was relying on it.",
            "If nothing happens, the model did not need it.",
        ], notes="Permutation importance. More honest than the built-in feature_importances_, which favours columns with many "
                 "different values.")

        def bars():
            from sklearn.inspection import permutation_importance as pi
            r = pi(self.ns["forest"], self.ns["X_te"], self.ns["y_te"], n_repeats=20, random_state=0).importances_mean
            o = np.argsort(-r)[:6]
            return hbars([(self.ns["X"].columns[i], r[i], BLUE, f"{r[i]:.2f}") for i in o], unit=8.0, h=0.27, size=20, hidden=range(6))

        self.chunk('''
            from sklearn.inspection import permutation_importance
            result = permutation_importance(forest, X_te, y_te,
                                            n_repeats=20, random_state=0)
            order = result.importances_mean.argsort()[::-1]
            print(list(X.columns[order[:6]]))
        ''', kind="predict", prompt="Which element will this forest rely on most: C, Ni, Co, Ti or Cr? Vote with hands.",
            visual=bars, after=lambda v: [a for r in v for a in reveal(r)], gap=0.25,
            notes="Most will say carbon. The picture shows the drop in R² when each column is shuffled.",
            answer_notes="Titanium, by far. These are mostly maraging steels: almost no carbon, hardened by fine Ni3Ti and Ni3Mo "
                         "precipitates. Carbon is only fifth. The model found the right metallurgy for this data set, which "
                         "is not the metallurgy of plain carbon steel.")

        def scatter():
            g = plot([0, 22, 5], [0, 18, 6], "Ni (wt%)", "Cr (wt%)", xnum=[0, 5, 10, 15, 20], ynum=[0, 6, 12, 18], w=6.6, h=2.1)
            for a, b in zip(self.ns["X"]["Ni"], self.ns["X"]["Cr"]):
                g.add(Dot(g.ax.c2p(a, b), radius=0.045, color=BLUE, fill_opacity=0.5))
            return g

        self.chunk('''
            print("correlation of Ni and Cr:", round(X["Ni"].corr(X["Cr"]), 2))
        ''', kind="cold", prompt="Steels high in nickel are low in chromium here. What does that do to the importance of each?",
            visual=scatter, notes="Each dot is one steel.",
            answer_notes="-0.81. If you shuffle Ni, the model can still guess from Cr, so both look less important than they are. "
                         "Correlated features share the credit. Low importance does not mean irrelevant.")

    # ------------------------------------------------------------ 4
    def limits(self):
        self.concept("4  A forest cannot go beyond its data", [
            "Every leaf stores an average of training strengths.",
            "The forest averages those averages.",
            "So it can <b>never</b> predict above the best steel it has seen.",
        ], notes="That is a serious limit when the goal is a record-breaking material.")

        def top():
            g = plot([1500, 2600, 500], [0, 2, 1], "yield strength (MPa)", "", xnum=[1500, 2000, 2500], w=8.0, h=1.4)
            y = self.ns["y"]
            g.add(DashedLine(g.ax.c2p(y[y < 1800].max(), 0), g.ax.c2p(y[y < 1800].max(), 2.1), color=GREY, stroke_width=4))
            g.add(T("best in training", 18, GREY).next_to(g.ax.c2p(1798, 2.1), UP, buff=0.05))
            g.add(*[Dot(g.ax.c2p(v, 1.4), radius=0.07, color=GREEN) for v in y[y >= 1800]])
            g.add(T("measured", 18, GREEN).next_to(g.ax.c2p(1500, 1.4), LEFT, buff=0.1),
                  T("predicted", 18, RED).next_to(g.ax.c2p(1500, 0.6), LEFT, buff=0.1))
            return g

        def top_after(v):
            p = self.ns["guess"]
            return [FadeIn(VGroup(*[Dot(v.ax.c2p(max(x, 1500), 0.6), radius=0.07, color=RED) for x in p]))]

        self.chunk('''
            weak = y < 1800
            forest.fit(X[weak], y[weak])
            guess = forest.predict(X[~weak])
            print("measured: mean", round(y[~weak].mean()))
            print("forest:   mean", round(guess.mean()),
                  "highest", round(guess.max()))
        ''', kind="predict", prompt="Train only on steels below 1,800 MPa. What will the forest say about the 29 stronger ones?",
            visual=top, after=top_after, gap=0.25, notes="Green dots: the 29 real strengths. Everything left of the dashed line was training data.",
            answer_notes="It predicts about 1,540 on average for steels that really reach about 2,090. Not one prediction passes 1,800. "
                         "Predictions below 1,500 are drawn at the left edge.")
