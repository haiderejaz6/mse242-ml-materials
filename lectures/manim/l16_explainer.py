"""MSE-242 Lecture 16: hyperparameters and benchmarks, as a concept explainer (312 real steels)."""
import warnings

from explainer import *
from explainer import Explainer
from steels_data import load
from w08 import L16_S4_Split, L16_S5_Bench, L16_S6_Project

warnings.filterwarnings("ignore")


class L16_Tuning(Explainer):
    def construct(self):
        self.ns["X"], self.ns["y"] = load()
        self.ns.update(np=np)
        self.title("Hyperparameters", "and Benchmarks", 16, 8,
                   "How to tune a model without fooling yourself, and how to compare with published work. The data is the steel "
                   "data set of mini-project 1.")
        self.kinds()
        self.search()
        self.optimism()
        self.embed(L16_S5_Bench)
        self.embed(L16_S6_Project)
        self.closing(["Hyperparameters are chosen by CV, never by the test set",
                      "The winning CV score is optimistic: keep a final test",
                      "Benchmarks fix data, splits and metric so results compare"],
                     "design a fair comparison for mini-project 1", "after the mid-terms: learning without labels")

    # ------------------------------------------------------------ 1
    def kinds(self):
        self.concept("1  Learned or chosen?", [
            "A <b>parameter</b> is learned from the data by <b>fit</b>.",
            "A <b>hyperparameter</b> is set by you before <b>fit</b>.",
            "Learned: a line's slope. Chosen: the k in kNN.",
        ], notes="Quick check: who sets it, the data or you?")

        def tree():
            from sklearn.tree import DecisionTreeRegressor
            t = DecisionTreeRegressor(max_depth=2, random_state=0).fit(self.ns["X"], self.ns["y"]).tree_
            c = self.ns["X"].columns

            def node(i):
                if t.children_left[i] < 0:
                    return card(f"{t.value[i][0][0]:.0f} MPa", 1.7, 0.5, fill=PALE, stroke=ORANGE, size=18)
                return card(f"{c[t.feature[i]]} < {t.threshold[i]:.2f} %", 2.1, 0.5, size=18)
            root = node(0)
            kids = [t.children_left[0], t.children_right[0]]
            mids = VGroup(*[node(k) for k in kids]).arrange(RIGHT, buff=2.2).next_to(root, DOWN, buff=0.35)
            g = VGroup(root, mids)
            for k, m in zip(kids, mids):
                g.add(Line(root.get_bottom(), m.get_top(), color=GREY))
                if t.children_left[k] >= 0:
                    leaves = VGroup(node(t.children_left[k]), node(t.children_right[k])).arrange(RIGHT, buff=0.2).next_to(m, DOWN, buff=0.35)
                    g.add(leaves, *[Line(m.get_bottom(), q.get_top(), color=GREY) for q in leaves])
            return g

        self.chunk('''
            from sklearn.tree import DecisionTreeRegressor
            tree = DecisionTreeRegressor(max_depth=2, random_state=0)
            tree.fit(X, y)
            print(tree.tree_.node_count, "nodes")
        ''', kind="cold", prompt="In this picture and code, point at one parameter and one hyperparameter.", visual=tree,
            notes="The tree was fitted to the steels. Let one student point at the screen.",
            answer_notes="Hyperparameter: max_depth=2, because we typed it. Parameters: every element, every cut value and "
                         "every MPa value in the boxes, because fit found them.")

    # ------------------------------------------------------------ 2
    def search(self):
        self.concept("2  Let cross-validation choose", [
            "<b>Grid search</b>: try every combination on a list.",
            "<b>Random search</b>: try random combinations, same budget.",
            "Both judge each setting by cross-validation.",
        ], notes="Neither of them looks at the test set.")
        self.chunk('''
            from sklearn.model_selection import (GridSearchCV, KFold,
                RandomizedSearchCV, train_test_split)
            X_tr, X_te, y_tr, y_te = train_test_split(
                X, y, test_size=0.2, random_state=0)
            cv = KFold(5, shuffle=True, random_state=0)
            print(len(X_tr), "to tune on,", len(X_te), "locked away")
        ''', visual=lambda: VGroup(card("249 steels: train and tune, with 5-fold CV", 6.4, 0.8, size=24),
                                   card("63: final test", 2.8, 0.8, fill=PALE, stroke=ORANGE, size=24)).arrange(RIGHT, buff=0.15),
            notes="First action of any project: lock the test set.")

        def heat(hidden=True):
            def build():
                rates, depths = ["0.01", "0.03", "0.1", "0.3"], ["1", "2", "3", "5"]
                s = -self.ns["grid"].cv_results_["mean_test_score"].reshape(4, 4)
                cells = VGroup(*[Rectangle(width=1.25, height=0.42, fill_color=BLUE, stroke_color=GREY, stroke_width=1.5,
                                           fill_opacity=0.1 + 0.85 * float((s.max() - s[i, j]) / (s.max() - s.min())))
                                 for i in range(4) for j in range(4)]).arrange_in_grid(4, 4, buff=0)
                nums = VGroup(*[T(f"{s[i, j]:.0f}", 18, "#FFFFFF" if s[i, j] < 125 else INK).move_to(cells[4 * i + j])
                                for i in range(4) for j in range(4)])
                lab = VGroup(*[T(r, 17, GREY).next_to(cells[4 * i], LEFT, buff=0.15) for i, r in enumerate(rates)],
                             *[T(d, 17, GREY).next_to(cells[j], UP, buff=0.08) for j, d in enumerate(depths)])
                g = VGroup(cells, nums, lab, T("max_depth", 18, GREY).next_to(cells, UP, buff=0.35),
                           T("learning_rate", 18, GREY).next_to(cells, LEFT, buff=0.8))
                g.cells, g.nums, g.best = cells, nums, int(np.argmin(s))
                if hidden:
                    g.ops = [c.get_fill_opacity() for c in cells]
                    cells.set_fill(opacity=0)
                    nums.set_opacity(0)
                return g
            return build

        def fill(v):
            ring = Rectangle(width=v.cells[0].width, height=v.cells[0].height, color=RED, stroke_width=7).move_to(v.cells[v.best])
            return [*[c.animate.set_fill(BLUE, opacity=o) for c, o in zip(v.cells, v.ops)], v.nums.animate.set_opacity(1), Create(ring)]

        self.chunk('''
            from sklearn.ensemble import GradientBoostingRegressor
            model = GradientBoostingRegressor(random_state=0)
            choices = {"learning_rate": [0.01, 0.03, 0.1, 0.3],
                       "max_depth": [1, 2, 3, 5]}
            grid = GridSearchCV(model, choices, cv=cv,
                                scoring="neg_mean_absolute_error")
            grid.fit(X_tr, y_tr)
            print(len(grid.cv_results_["params"]) * grid.n_splits_, "fits")
            print(grid.best_params_, round(-grid.best_score_), "MPa")
        ''', kind="predict", prompt="4 learning rates, 4 depths, 5 folds. How many models does this train? Which corner wins?",
            visual=heat(), after=fill, gap=0.22,
            notes="Gradient boosting: small trees added one after another, each correcting the last. learning_rate is how much "
                  "each new tree counts. Let them multiply first.",
            answer_notes="80 models. Darker is better. The slow, shallow corner underfits at about 200 MPa; the best cell is learning "
                         "rate 0.1 with depth 5, about 97 MPa. Note that several cells are within a few MPa of it.")

        def compare():
            g = plot([0, 3, 1], [0, 6, 1], "learning rate (10 times per step)", "max_depth", ynum=[1, 3, 5], w=6.0, h=2.0)
            lx = lambda r: 1.5 * (np.log10(r) + 2)  # noqa: E731
            g.add(*[Dot(g.ax.c2p(lx(r) + 0.15, d), radius=0.07, color=GREY) for r in [0.01, 0.03, 0.1, 0.3] for d in [1, 2, 3, 5]])
            g.add(T("grey: grid", 18, GREY).next_to(g.ax, RIGHT, buff=0.2).shift(UP * 0.3))
            g.lx = lx
            return g

        def compare_after(v):
            ps = self.ns["rand"].cv_results_["params"]
            ds = VGroup(*[Dot(v.ax.c2p(v.lx(p["learning_rate"]) + 0.15, p["max_depth"]), radius=0.09, color=ORANGE) for p in ps])
            return [LaggedStart(*[FadeIn(d) for d in ds], lag_ratio=0.1),
                    FadeIn(T("orange: random", 18, ORANGE).next_to(v.ax, RIGHT, buff=0.2).shift(DOWN * 0.1))]

        self.chunk('''
            from scipy.stats import loguniform, randint
            ranges = {"learning_rate": loguniform(0.01, 0.5),
                      "max_depth": randint(1, 6)}
            rand = RandomizedSearchCV(model, ranges, n_iter=16, cv=cv,
                scoring="neg_mean_absolute_error", random_state=0)
            rand.fit(X_tr, y_tr)
            print("random search:", round(-rand.best_score_), "MPa")
        ''', visual=compare, after=compare_after, gap=0.25,
            notes="Same budget: 16 settings.",
            answer_notes="About the same score as the grid. The grid only ever tries 4 learning rates; random search tries 16 different "
                         "ones. That helps when one hyperparameter matters much more than the other.")

    # ------------------------------------------------------------ 3
    def optimism(self):
        self.concept("3  The winner's score is too good", [
            "Try 60 settings and keep the best score.",
            "Part of that score is skill, and part is <b>luck</b>.",
            "Only data the search never touched gives the honest number.",
        ], notes="Same as picking the best of 60 students after one quiz: some of the best score is a lucky day.")

        def pairs():
            return plot([0, 13, 13], [90, 180, 30], "12 repeats of the same search", "MAE (MPa)", ynum=[90, 120, 150, 180], w=8.0, h=2.0)

        def pairs_after(v):
            a, b = np.array(self.ns["promised"]), np.array(self.ns["real"])
            clip = lambda z: min(max(z, 90), 180)  # noqa: E731
            g = VGroup()
            for i, (p, q) in enumerate(zip(a, b)):
                g.add(Line(v.ax.c2p(i + 1, clip(p)), v.ax.c2p(i + 1, clip(q)), color=GREY, stroke_width=3),
                      Dot(v.ax.c2p(i + 1, clip(p)), radius=0.09, color=ORANGE), Dot(v.ax.c2p(i + 1, clip(q)), radius=0.09, color=BLUE))
            key = VGroup(T("orange: promised by the search", 18, ORANGE), T("blue: on new steels", 18, BLUE)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            return [FadeIn(g), FadeIn(key.move_to(self.out_box.get_right() + LEFT * 0.3, aligned_edge=RIGHT))]

        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler
        from sklearn.svm import SVR
        settings = {"svr__C": np.logspace(0, 5, 40), "svr__gamma": np.logspace(-3, 1, 40), "svr__epsilon": [1, 10, 50]}

        def tune(seed):
            from sklearn.model_selection import KFold, RandomizedSearchCV
            return RandomizedSearchCV(make_pipeline(StandardScaler(), SVR()), settings, n_iter=60, random_state=seed,
                                      cv=KFold(5, shuffle=True, random_state=seed), scoring="neg_mean_absolute_error")

        self.ns["tune_60_settings"] = tune
        self.chunk('''
            promised, real = [], []
            for seed in range(12):
                A, B, a, b = train_test_split(X, y, train_size=60,
                                              random_state=seed)
                search = tune_60_settings(seed).fit(A, a)
                promised.append(-search.best_score_)
                real.append(-search.score(B, b))
            print("promised", round(np.mean(promised)), "MPa")
            print("real    ", round(np.mean(real)), "MPa")
        ''', kind="predict", prompt="Tune on only 60 steels, then test on the other 252. Will the best CV score hold up?",
            visual=pairs, after=pairs_after, gap=0.2,
            notes="tune_60_settings is a random search over 60 settings of one model (a support vector regressor), like the "
                  "search on the last slide. We repeat the whole experiment 12 times.",
            answer_notes="On average the search promises about 130 and delivers about 149 MPa. It is not wrong every time, but it is too "
                         "good on average. The smaller the data and the longer the search, the bigger this gap.")
        self.embed(L16_S4_Split)
