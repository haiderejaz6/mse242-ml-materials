"""MSE-242 Lecture 10: cross-validation and regularisation, as a concept explainer (real band-gap data)."""
import warnings

from sklearn.linear_model import Lasso, LinearRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from bandgap_data import load
from explainer import *
from explainer import Explainer

warnings.filterwarnings("ignore")


class L10_CV(Explainer):
    def construct(self):
        self.ns["X_all"], self.ns["y_all"], _ = load()
        self.ns.update(np=np, make_pipeline=make_pipeline, StandardScaler=StandardScaler)
        self.title("Cross-Validation", "and Regularisation", 10, 5,
                   "Today: a fairer judge than one test split, and a way to tame flexible models. Every score on screen is "
                   "computed from our band gap table.")
        self.judge()
        self.weights()
        self.alpha()
        self.closing(["k-fold CV: every row is tested once; report mean ± spread",
                      "Ridge and lasso shrink weights; alpha sets how much",
                      "Choose alpha by CV; touch the test set once"],
                     "cross-validation and choosing alpha", "classification and logistic regression (week 6)")

    # ------------------------------------------------------------ 1
    def score_axis(self):
        return plot([0.4, 1.1, 0.1], [0, 1, 1], "test MAE (eV)", "", xnum=[0.4, 0.6, 0.8, 1.0], w=8.4, h=0.9)

    def judge(self):
        self.concept("1  One split is a noisy judge", [
            "Small data sets are normal in materials work.",
            "With one random test split, the score depends on <b>luck</b>:",
            "which compounds happened to land in the test set.",
        ], notes="Ask: if your neighbour splits the same data with a different random seed, do you get the same score?")
        self.chunk('''
            from sklearn.metrics import mean_absolute_error as mae
            from sklearn.model_selection import (
                KFold, cross_val_score, train_test_split)
            rng = np.random.default_rng(0)
            rows = rng.choice(len(y_all), 300, replace=False)
            X, y = X_all.iloc[rows], y_all.iloc[rows]
            print(X.shape)
        ''', visual=lambda: VGroup(card("300 compounds for today", 3.6, 0.9, size=24),
                                   card("4,304 locked away until the end", 5.4, 0.9, fill=PALE, stroke=ORANGE, size=24))
            .arrange(RIGHT, buff=0.2),
            notes="We pretend to have only 300 measured compounds, like a typical lab data set. The rest is kept as an "
                  "honest final test.")

        def dots_after(v):
            s = self.ns["scores"]
            ds = VGroup(*[Dot(v.ax.c2p(x, 0.35 + 0.3 * (i % 2)), radius=0.12, color=BLUE) for i, x in enumerate(s)])
            return [LaggedStart(*[FadeIn(d, scale=2) for d in ds], lag_ratio=0.2)]

        self.chunk('''
            from sklearn.neighbors import KNeighborsRegressor
            knn = make_pipeline(StandardScaler(), KNeighborsRegressor(5))
            scores = []
            for seed in range(8):
                A, B, a, b = train_test_split(
                    X, y, test_size=0.2, random_state=seed)
                scores.append(mae(b, knn.fit(A, a).predict(B)))
            print(round(min(scores), 2), "to", round(max(scores), 2))
        ''', kind="predict", prompt="Same model, same 300 compounds, 8 random splits. How far apart are the best and worst score?",
            visual=self.score_axis, after=dots_after, gap=0.25,
            notes="Collect a guess for the lowest and the highest score.",
            answer_notes="0.49 to 0.91 eV. Nothing changed except which 60 compounds were in the test set. A paper "
                         "that reports one split could have reported any of these.")

        def folds(k=5):
            g = VGroup()
            for i in range(k):
                row = VGroup(*[Rectangle(width=1.05, height=0.3, fill_color=ORANGE if j == i else LIGHT, fill_opacity=1,
                                         stroke_color=BLUE, stroke_width=1.5) for j in range(k)]).arrange(RIGHT, buff=0.06)
                g.add(VGroup(T(f"round {i + 1}", 18, GREY).next_to(row, LEFT, buff=0.2), row))
            g.arrange(DOWN, buff=0.1, aligned_edge=RIGHT)
            room = Rectangle(width=1.5, height=0.1, stroke_width=0, fill_opacity=0).next_to(g, RIGHT, buff=0.2)
            out = VGroup(g, room)
            out.rows = g
            return out

        def folds_after(v):
            return [LaggedStart(*[FadeIn(T(f"{s:.2f} eV", 20, ORANGE, "BOLD").next_to(r, RIGHT, buff=0.25))
                                  for r, s in zip(v.rows, self.ns["five"])], lag_ratio=0.3)]

        self.chunk('''
            cv = KFold(5, shuffle=True, random_state=0)
            five = -cross_val_score(knn, X, y, cv=cv,
                                    scoring="neg_mean_absolute_error")
            print(five.round(2))
        ''', visual=folds, after=folds_after,
            notes="Cut the data into 5 parts. Each part (orange) is the test set exactly once. sklearn reports errors as "
                  "negative scores, so we flip the sign.",
            answer_notes="Five honest scores from one data set. Every compound was tested once.")
        self.chunk('''
            print(f"{five.mean():.2f} ± {five.std(ddof=1):.2f} eV")
        ''', visual=folds, after=folds_after,
            notes="Two numbers summarise the five: the centre and the spread. ddof=1 gives the sample standard "
                  "deviation, the same formula as on the worksheet.",
            answer_notes="0.70 plus or minus 0.12 eV. Always report both.")

        def two():
            from sklearn.model_selection import cross_val_score as cvs
            from sklearn.neighbors import KNeighborsRegressor as K
            g = plot([0, 3, 1], [0.4, 1.2, 0.2], "", "fold MAE (eV)", ynum=[0.4, 0.6, 0.8, 1.0, 1.2], w=8.4, h=2.6)
            for i, (k, col) in enumerate([(5, BLUE), (3, ORANGE)]):
                s = -cvs(make_pipeline(StandardScaler(), K(k)), self.ns["X"], self.ns["y"], cv=self.ns["cv"],
                         scoring="neg_mean_absolute_error")
                g.add(*[Dot(g.ax.c2p(i + 1 + (j - 2) * 0.07, v), radius=0.1, color=col) for j, v in enumerate(s)])
                g.add(T(f"k = {k}:  {s.mean():.2f} ± {s.std(ddof=1):.2f}", 22, col, "BOLD")
                      .next_to(g.ax.c2p(i + 1, 0.4), DOWN, buff=0.15))
            return g

        def two_reveal(v):
            self.play(FadeIn(lines(["The means differ by 0.04 eV; the folds spread by more than 0.1 eV.",
                                    "This is noise. Prefer the simpler or steadier model."], 24, BLUE)
                             .next_to(v, DOWN, buff=0.3)))

        self.question("cold", "k = 5 has the lower mean. Would you tell your supervisor that it is the better model?",
                      two, two_reveal, notes="Let one student argue yes and one argue no before clicking.",
                      answer_notes="No. The difference in means is far smaller than the spread between folds. "
                                   "Worksheet question 1 asks for the same judgement with other numbers.")

    # ------------------------------------------------------------ 2
    def weights(self):
        self.concept("2  Put a price on large weights", [
            "132 features and 300 rows: a linear model can bend to every row.",
            "It does so with <b>large weights</b> that cancel each other.",
            "Ridge and lasso add a price: <b>error + alpha × size of the weights</b>.",
        ], notes="Ridge charges for the squared weights, lasso for their absolute size. alpha is the price.")

        def coefs(model):
            return make_pipeline(StandardScaler(), model).fit(self.ns["X"], self.ns["y"])[-1].coef_

        pick = np.argsort(-np.abs(coefs(LinearRegression())))[::4][:33]

        def bars(model, col, lim=5, before=None):
            def build():
                g = plot([0, 33, 33], [-lim, lim, lim], "33 of the 132 features", "weight", ynum=[-lim, 0, lim], w=8.2, h=1.7)
                for m, tone, fade in ((before, RED, 0.25), (model, col, 1)):
                    for i, c in enumerate(coefs(m)[pick] if m is not None else []):
                        g.add(Line(g.ax.c2p(i + 0.5, 0), g.ax.c2p(i + 0.5, c), color=tone, stroke_width=9,
                                   stroke_opacity=fade))
                return g
            return build

        self.chunk('''
            from sklearn.linear_model import LinearRegression
            def check(model):
                pipe = make_pipeline(StandardScaler(), model)
                test = -cross_val_score(pipe, X, y, cv=cv,
                            scoring="neg_mean_absolute_error").mean()
                train = mae(y, pipe.fit(X, y).predict(X))
                print(f"training {train:.2f}, CV {test:.2f}")
            check(LinearRegression())
        ''', visual=bars(LinearRegression(), RED),
            notes="A plain linear model on 300 rows. Look at the weights: some are around 5 eV per standard deviation, "
                  "with opposite signs.",
            answer_notes="0.64 on the rows it has seen, 1.14 on new ones. That gap is overfitting.")
        self.chunk('''
            from sklearn.linear_model import Ridge
            check(Ridge(alpha=100))
        ''', kind="predict", prompt="Ridge makes the training error worse. What happens to the cross-validated error (1.14)?",
            visual=bars(Ridge(100), GREEN, before=LinearRegression()),
            notes="Faint red: the old weights. Green: ridge, on the same scale. Ridge has squeezed every weight close to zero.",
            answer_notes="It falls from 1.14 to 0.80 eV. We gave up a little on the training rows and gained a lot on new ones.")

        def kept():
            c = coefs(Lasso(0.1))
            g = VGroup(*[Square(0.3, fill_color=GREY, fill_opacity=0.2, stroke_width=0) for _ in c]).arrange_in_grid(6, 22, buff=0.05)
            g.keep = [g[i] for i in np.flatnonzero(c)]
            return g

        self.chunk('''
            from sklearn.linear_model import Lasso
            lasso = make_pipeline(StandardScaler(), Lasso(alpha=0.1))
            weights = lasso.fit(X, y)[-1].coef_
            print((weights != 0).sum(), "features kept")
            check(Lasso(alpha=0.1))
        ''', kind="predict", prompt="Lasso can set weights to exactly zero. How many of the 132 features survive at alpha = 0.1?",
            visual=kept, after=lambda v: [s.animate.set_fill(GREEN, 1) for s in v.keep],
            notes="Each square is one feature. Take guesses.",
            answer_notes="13 of 132, with the same error as ridge. Lasso gives a short list you can discuss as a materials "
                         "engineer. Ridge shrinks every weight but keeps them all.")

    # ------------------------------------------------------------ 3
    def alpha(self):
        self.concept("3  Who chooses alpha?", [
            "Too small a price: the model still overfits.",
            "Too large: every weight is crushed and it underfits.",
            "Try several and let <b>cross-validation</b> choose.",
        ], notes="alpha is not learned by the fit. We choose it, so we need a fair way to choose.")

        def sweep():
            g = plot([0, 8, 1], [0.7, 1.2, 0.1], " ", "CV MAE (eV)", xnum=[1], ynum=[0.8, 1.0, 1.2], w=7.6, h=1.9)
            g[1][0][0].set_opacity(0)
            g.add(*[T(f"{10.0 ** (i - 3):g}", 18, GREY).next_to(g.ax.c2p(i, 0.7), DOWN, buff=0.12) for i in range(1, 8)],
                  T("alpha", 20, GREY).next_to(g.ax.c2p(4, 0.7), DOWN, buff=0.45))
            return g

        def sweep_after(v):
            r = self.ns["result"]
            xs = [np.log10(a) + 3 for a in r]
            ds = VGroup(*[Dot(v.ax.c2p(x, e), radius=0.1, color=BLUE) for x, e in zip(xs, r.values())])
            best = min(r, key=r.get)
            lab = T(f"alpha = {best}", 22, GREEN, "BOLD").next_to(v.ax.c2p(np.log10(best) + 3, r[best]), UP, buff=0.35)
            ring = Circle(radius=0.2, color=GREEN, stroke_width=5).move_to(v.ax.c2p(np.log10(best) + 3, r[best]))
            return [FadeIn(polyline(v.ax, xs, r.values())), FadeIn(ds), Create(ring), FadeIn(lab)]

        self.chunk('''
            result = {}
            for alpha in [0.01, 0.1, 1, 10, 100, 1000, 10000]:
                pipe = make_pipeline(StandardScaler(), Ridge(alpha))
                result[alpha] = -cross_val_score(pipe, X, y, cv=cv,
                    scoring="neg_mean_absolute_error").mean()
            best_alpha = min(result, key=result.get)
            print(best_alpha, round(result[best_alpha], 2))
        ''', visual=sweep, after=sweep_after,
            notes="Ask the class to sketch the shape of the curve in the air before you click.",
            answer_notes="The U-curve from lecture 9, turned sideways: overfitting on the left, underfitting on the right, "
                         "best near alpha = 100.")

        def final():
            tr = card("300 rows: choose alpha by CV, then refit", 5.6, 0.9, size=22)
            te = card("4,304 untouched rows", 3.6, 0.9, fill=PALE, stroke=ORANGE, size=22)
            return VGroup(tr, te).arrange(RIGHT, buff=0.15)

        self.chunk('''
            best = make_pipeline(StandardScaler(), Ridge(alpha=100))
            best.fit(X, y)
            rest = np.setdiff1d(np.arange(len(y_all)), rows)
            guess = best.predict(X_all.iloc[rest])
            print(round(mae(y_all.iloc[rest], guess), 2))
        ''', kind="predict", prompt="CV promised about 0.80 eV. Now unlock the 4,304 compounds, once. Will the promise hold?",
            visual=final, notes="This is the only time the locked data is used.",
            answer_notes="0.79 eV, against a promise of 0.80: cross-validation on 300 rows predicted the error on thousands of new "
                         "compounds.")
