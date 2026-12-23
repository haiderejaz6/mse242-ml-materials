"""MSE-242 Lecture 12: judging a classifier, as a concept explainer (real band-gap data)."""
import warnings

from bandgap_data import load
from explainer import *
from explainer import Explainer
from w06 import L12_S6_Bartel

warnings.filterwarnings("ignore")


def matrix(vals, rows, cols, w=2.0, h=0.62, hidden=False):
    """Confusion matrix picture: diagonal green, the rest red."""
    n = len(rows)
    t = table([[""] + cols] + [[r] + ["."] * n for r in rows], [2.3] + [w] * n, h, 20,
              fills={(i + 1, j + 1): "#E3F1E4" if i == j else "#FBE3E3" for i in range(n) for j in range(n)})
    for i in range(n):
        for j in range(n):
            t[i + 1][j + 1][1].set_opacity(0)
    nums = VGroup(*[T(str(vals[i][j]), 28, INK, "BOLD").move_to(t[i + 1][j + 1][0]) for i in range(n) for j in range(n)])
    if hidden:
        nums.set_opacity(0)
    g = VGroup(t, nums)
    g.t, g.nums = t, nums
    return g


class L12_Judging(Explainer):
    def construct(self):
        self.ns["X"], self.ns["gap"], _ = load()
        self.ns["np"] = np
        self.title("Judging", "a Classifier", 12, 6,
                   "Accuracy is the obvious score, and on materials screens it is usually the wrong one. Today's screen: "
                   "find wide-gap insulators among our 4,604 compounds.")
        self.trap()
        self.boxes()
        self.threshold()
        self.closing(["Write the confusion matrix first",
                      "Precision: flagged and right; recall: found of the real ones",
                      "Pick the threshold from the cost of a miss vs a false alarm"],
                     "build a confusion matrix and choose a threshold", "decision trees, which draw boxes instead of lines")

    # ------------------------------------------------------------ 1
    def trap(self):
        self.concept("1  When 96 percent is not good", [
            "The compounds we search for are usually <b>rare</b>.",
            "Then a model that never finds one can still be right almost always.",
            "Accuracy counts all answers the same. A search does not.",
        ], notes="Our example: transparent insulators with a gap above 4 eV, useful as dielectrics and window layers.")

        def dots():
            g = VGroup(*[Square(0.24, fill_color=ORANGE if i < 4 else BLUE, fill_opacity=1 if i < 4 else 0.3, stroke_width=0)
                         for i in range(100)]).arrange_in_grid(4, 25, buff=0.08)
            cap = T("orange = gap above 4 eV, about 4 in every 100", 20, GREY).next_to(g, DOWN, buff=0.15)
            return VGroup(g, cap)

        self.chunk('''
            from sklearn.model_selection import train_test_split
            wide = (gap > 4).astype(int)
            X_tr, X_te, y_tr, y_te = train_test_split(
                X, wide, test_size=0.25, random_state=0, stratify=wide)
            print("all: ", wide.sum(), "of", len(wide))
            print("test:", y_te.sum(), "of", len(y_te))
        ''', visual=dots, notes="stratify keeps the same share of rare compounds in training and test.",
            answer_notes="180 of 4,604 are wide-gap. The test set has 45 of them among 1,151.")
        self.chunk('''
            from sklearn.metrics import accuracy_score
            lazy = np.zeros(len(y_te), dtype=int)  # always "no"
            print(f"{accuracy_score(y_te, lazy):.1%}")
        ''', kind="predict", prompt="A lazy model says 'not wide-gap' to everything. What is its accuracy?",
            visual=dots, notes="Let them work it out from 45 of 1,151.",
            answer_notes="96.1%, and it finds nothing.")

        def bars():
            a = float((self.ns["lazy"] == self.ns["y_te"]).mean())
            b = float((self.ns["pred"] == self.ns["y_te"]).mean())
            return hbars([("lazy model", a, GREY, f"{a:.1%}"), ("random forest", b, BLUE, f"{b:.1%}")], unit=5.0, hidden=(1,))

        self.chunk('''
            from sklearn.ensemble import RandomForestClassifier
            forest = RandomForestClassifier(200, random_state=0)
            pred = forest.fit(X_tr, y_tr).predict(X_te)
            print(f"{accuracy_score(y_te, pred):.1%}")
        ''', visual=bars, after=lambda v: reveal(v[1]),
            notes="Now a real model.",
            answer_notes="97.8%. It looks barely better than doing nothing. Accuracy cannot tell us whether the forest "
                         "is useful, so we need to look inside the number.")

    # ------------------------------------------------------------ 2
    def boxes(self):
        self.concept("2  Count the two kinds of mistake", [
            "A <b>false alarm</b>: flagged, but not wide-gap.",
            "A <b>miss</b>: wide-gap, but not flagged.",
            "The confusion matrix counts both separately.",
        ], notes="In a screen, a false alarm costs an extra calculation. A miss costs a material you will never look at again.")

        rows, cols = ["truly other", "truly wide"], ["predicted other", "predicted wide"]

        def cm(hidden):
            return lambda: matrix(self.ns["cm"].tolist() if "cm" in self.ns else [[0, 0], [0, 0]], rows, cols, 2.6, 0.62, hidden)

        self.chunk('''
            from sklearn.metrics import confusion_matrix
            cm = confusion_matrix(y_te, pred)
            print(cm)
        ''', visual=cm(True), after=lambda v: [v.nums.animate.set_opacity(1)],
            notes="Rows are the truth, columns the prediction. Green is right, red is wrong.",
            answer_notes="1098 and 28 right. 8 false alarms, 17 misses out of 45 real ones.")

        def frames(v):
            t = v.t
            a, b, c = t[1][2][0], t[2][1][0], t[2][2][0]  # the cell boxes
            col = Rectangle(width=a.width, height=2 * a.height, color=ORANGE, stroke_width=7).move_to(VGroup(a, c))
            row = Rectangle(width=2 * b.width, height=b.height, color=GREEN, stroke_width=7).move_to(VGroup(b, c))
            txt = VGroup(T("precision: down the orange column", 22, ORANGE), T("recall: along the green row", 22, GREEN)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            return [Create(col), Create(row), FadeIn(txt.move_to(self.out_box.get_right() + LEFT * 0.3, aligned_edge=RIGHT))]

        self.chunk('''
            from sklearn.metrics import precision_score, recall_score
            print(f"precision {precision_score(y_te, pred):.2f}")
            print(f"recall    {recall_score(y_te, pred):.2f}")
        ''', kind="trace", prompt="Precision: of those we flagged, how many were right?\n"
                                  "Recall: of the real ones, how many did we find?",
            visual=cm(False), after=frames, notes="One minute with pen and paper. Cold-call one pair for each number.",
            answer_notes="Precision 28 / 36 = 0.78. Recall 28 / 45 = 0.62. So the 97.8% model misses more than a third of what "
                         "we were looking for. F1 = 2PR / (P + R) = 0.69 is one number that is high only when both are.")

        def three():
            v = self.ns.get("cm3")
            names = ["metal", "narrow", "wide"]
            return matrix(v.tolist() if v is not None else [[0] * 3] * 3, names, names, 1.9, 0.52, True)

        self.chunk('''
            kind = np.select([gap == 0, gap <= 4], ["metal", "narrow"], "wide")
            forest.fit(X_tr, kind[X_tr.index])
            pred3 = forest.predict(X_te)
            cm3 = confusion_matrix(kind[X_te.index], pred3)
            print("mistakes:", cm3.sum() - np.trace(cm3), "of", cm3.sum())
        ''', kind="cold", prompt="Three classes: metal, narrow gap, wide gap. Which two will the model mix up most often?",
            visual=three, after=lambda v: [v.nums.animate.set_opacity(1)],
            notes="Same idea with three rows and three columns. The diagonal is still what the model got right.",
            answer_notes="Metal and narrow gap: 34 plus 43 of the 105 mistakes. Small gaps sit right next to zero. You will read a "
                         "six-class matrix like this in lecture 25.")

    # ------------------------------------------------------------ 3
    def threshold(self):
        self.concept("3  The cut at 0.5 is only a habit", [
            "The forest gives a <b>probability</b>; we turn it into yes or no.",
            "Flag more compounds and you miss fewer, with more false alarms.",
            "<b>You</b> choose the cut, from what each mistake costs.",
        ], notes="predict() uses 0.5 without telling you.")
        self.ns["forest"].fit(self.ns["X_tr"], self.ns["y_tr"])

        def strip(cut=0.5):
            def build():
                p, y = self.ns["forest"].predict_proba(self.ns["X_te"])[:, 1], self.ns["y_te"].to_numpy()
                g = plot([0, 1, 0.25], [0, 2, 1], "predicted probability of a wide gap", "", xnum=[0, 0.25, 0.5, 0.75, 1], w=8.4, h=1.5)
                g.add(T("wide", 18, GREEN).next_to(g.ax.c2p(0, 1.5), LEFT, buff=0.1), T("other", 18, RED).next_to(g.ax.c2p(0, 0.5), LEFT, buff=0.1))
                rng = np.random.default_rng(0)
                for a, b in zip(p, y):
                    if b or a >= 0.05:
                        g.add(Dot(g.ax.c2p(a, 0.5 + b + rng.uniform(-0.32, 0.32)), radius=0.055, color=GREEN if b else RED, fill_opacity=0.8))
                g.cut = DashedLine(g.ax.c2p(cut, 0), g.ax.c2p(cut, 2.1), color=BLUE, stroke_width=6)
                g.add(g.cut)
                return g
            return build

        def move(v):
            return [v.cut.animate.shift(v.ax.c2p(0.2, 0) - v.ax.c2p(0.5, 0))]

        self.chunk('''
            p = forest.predict_proba(X_te)[:, 1]
            for cut in [0.5, 0.2]:
                flag = p >= cut
                P, R = precision_score(y_te, flag), recall_score(y_te, flag)
                print(f"{cut}: {flag.sum()} flagged, precision {P:.2f}, recall {R:.2f}")
        ''', kind="predict", prompt="Move the cut from 0.5 to 0.2. Which score goes up, which goes down, and by how much?",
            visual=strip(), after=move, notes="Everything right of the dashed line is flagged. Compounds below 0.05 are not drawn, "
                                              "except the wide-gap ones.",
            answer_notes="Recall jumps from 0.62 to 0.91, precision falls from 0.78 to 0.55. We flag 75 instead of 36 compounds, and "
                         "find 41 of 45. If checking one costs a few hours of DFT, that is a good deal.")

        def roc():
            g = plot([0, 1, 0.5], [0, 1, 0.5], "false alarm rate", "recall", xnum=[0, 0.5, 1], ynum=[0, 0.5, 1], w=4.6, h=2.2)
            g.add(DashedLine(g.ax.c2p(0, 0), g.ax.c2p(1, 1), color=GREY), T("guessing", 18, GREY).move_to(g.ax.c2p(0.72, 0.5)))
            return g

        def roc_after(v):
            f, r = self.ns["false_alarm"], self.ns["recall"]
            return [Create(polyline(v.ax, f, r, BLUE, 6))]

        self.chunk('''
            from sklearn.metrics import roc_curve, roc_auc_score
            false_alarm, recall, cuts = roc_curve(y_te, p)
            print("AUC", round(roc_auc_score(y_te, p), 2))
        ''', visual=roc, after=roc_after, notes="Every possible cut at once: each point on the curve is one threshold.",
            answer_notes="0.99, close to perfect ranking: 1 is perfect, 0.5 is guessing. With rare classes AUC looks "
                         "flattering, so still report precision and recall at the cut you will use.")
        self.embed(L12_S6_Bartel)
