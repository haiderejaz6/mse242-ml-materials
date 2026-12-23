"""MSE-242 Week 7 decks: Lecture 13 (decision trees), Lecture 14 (random forests)."""
from mse242 import *
from manim import ReplacementTransform, Polygon


# =============================== Lecture 13 ===============================
class L13_S1_Title(Base):
    def construct(self):
        self.title("Decision Trees:", "Twenty Questions for Data", 13, 7,
                   "A tree is a list of yes/no questions. It is the building block of the random forest "
                   "we used in week 1, and metallurgists can read it.")


RNG = np.random.default_rng(13)
P13 = RNG.uniform([0.2, 0.2], [3.8, 3.8], (46, 2))
C13 = np.array([1 if (x > 1.6 and y > 1.2) or (x > 3.0) else 0 for x, y in P13])
C13[[3, 17, 30]] = 1 - C13[[3, 17, 30]]


class L13_S2_Boxes(Base):
    def construct(self):
        hd = header("A tree cuts feature space into boxes")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 4, 1], [0, 4, 1], "carbon (wt%) x 10", "nickel (wt%)", 4.6, 4.6,
                        xnum=[0, 1, 2, 3, 4], ynum=[0, 1, 2, 3, 4])
        VGroup(ax, deco).move_to([-3.0, -0.8, 0])
        self.play(Create(ax), FadeIn(deco))
        dots = VGroup(*[Dot(ax.c2p(*p), radius=0.08, color=BLUE if c else ORANGE) for p, c in zip(P13, C13)])
        key = VGroup(T("high strength", 22, BLUE), T("low strength", 22, ORANGE)).arrange(DOWN, aligned_edge=LEFT)
        key.move_to([3.2, 2.0, 0])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.02), FadeIn(key))
        self.next_slide(notes="Illustrative steels: two composition features, labelled high or low strength.")
        rules = VGroup()
        steps = [(Line(ax.c2p(1.6, 0), ax.c2p(1.6, 4), color=RED, stroke_width=6), "Q1: carbon > 1.6 ?"),
                 (Line(ax.c2p(1.6, 1.2), ax.c2p(4, 1.2), color=RED, stroke_width=6), "Q2 (if yes): nickel > 1.2 ?"),
                 (Line(ax.c2p(3.0, 0), ax.c2p(3.0, 1.2), color=RED, stroke_width=6), "Q3 (if no): carbon > 3.0 ?")]
        for i, (ln, txt) in enumerate(steps):
            r = T(txt, 24, INK)
            rules.add(r)
            rules.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            rules.next_to(ax, RIGHT, buff=0.6).align_to(ax, UP).shift(DOWN * 1.2)
            self.play(Create(ln), FadeIn(r))
            self.next_slide(notes=["The tree tries every feature and threshold and keeps the cut that best "
                                   "separates the classes.",
                                   "Each branch is split again, on its own data.",
                                   "Every cut is parallel to an axis, so a tree draws boxes, not curves."][i])
        leaf = T("each box = a leaf, one answer", 24, GREEN).next_to(rules, DOWN, buff=0.5).align_to(rules, LEFT)
        self.play(FadeIn(leaf))
        self.next_slide(notes="Prediction: find the box, give the majority label (classification) or the "
                              "average value (regression).")


def bar_node(m, n, label, w=1.6):
    tot = m + n
    box = Rectangle(width=w, height=0.5, stroke_color=GREY, stroke_width=2)
    fm = Rectangle(width=w * m / tot, height=0.5, fill_color=ORANGE, fill_opacity=1, stroke_width=0) if m else VGroup()
    fn = Rectangle(width=w * n / tot, height=0.5, fill_color=BLUE, fill_opacity=1, stroke_width=0) if n else VGroup()
    VGroup(fm, fn).arrange(RIGHT, buff=0).move_to(box)
    if not m:
        fn.move_to(box)
    if not n:
        fm.move_to(box)
    txt = T(f"{m} M, {n} N", 20).next_to(box, DOWN, buff=0.1)
    g = T(label, 20, RED).next_to(txt, DOWN, buff=0.05)
    return VGroup(box, fm, fn, txt, g)


class L13_S3_Gini(Base):
    def construct(self):
        hd = header("Gini impurity picks the best question")
        self.play(FadeIn(hd))
        f = under(T("Gini = 1 - (fraction M)² - (fraction N)²      0 = pure, 0.5 = 50:50", 26), hd, 0.35)
        self.play(FadeIn(f))
        root = bar_node(5, 5, "Gini 0.50").move_to([0, 1.2, 0])
        self.play(FadeIn(root))
        self.next_slide(notes="10 compounds, 5 metals and 5 non-metals: as mixed as it gets.")
        groups, ginis = [], []
        for i, ((a, b), (c, d), ga, gb, w, name, x) in enumerate([
                ((1, 5), (4, 0), "0.28", "0.00", "weighted 0.17", "EN range > 1.5 ?", -3.2),
                ((2, 4), (3, 1), "0.44", "0.38", "weighted 0.42", "radius > 1.4 ?", 0.0),
                ((2, 3), (3, 2), "0.48", "0.48", "weighted 0.48", "density > 5 ?", 3.2)]):
            q = T(name, 22, INK, "BOLD").move_to([x, -0.2, 0])
            l = bar_node(a, b, ga, 1.2).move_to([x - 0.75, -1.4, 0])
            r = bar_node(c, d, gb, 1.2).move_to([x + 0.75, -1.4, 0])
            wt = T(w, 24, BLUE if i == 0 else GREY, "BOLD").move_to([x, -2.9, 0])
            self.play(FadeIn(q), FadeIn(l[:4]), FadeIn(r[:4]))
            groups.append(VGroup(q, l[0], l[3], l[4], r[0], r[3], r[4], wt))
            ginis.append(VGroup(l[4], r[4], wt))
        self.ask("Which question separates metals from non-metals best?", -3.3,
                 notes="Vote with one, two or three fingers, by eye, before any numbers.")
        for i, g in enumerate(ginis):
            self.play(FadeIn(g))
            self.next_slide(notes=["Yes branch: 5 N and 1 M, Gini 0.28. No branch: 4 metals, pure. "
                                   "Weighted by size: 0.6 x 0.28 = 0.17.",
                                   "Radius split: 0.6 x 0.44 + 0.4 x 0.38 = 0.42.",
                                   "Density split barely helps: 0.48. The tree picks the lowest, the "
                                   "electronegativity split. The worksheet uses other numbers."][i])
        win = SurroundingRectangle_(groups[0])
        self.play(Create(win))
        self.next_slide()


def SurroundingRectangle_(mob):
    from manim import SurroundingRectangle
    return SurroundingRectangle(mob, color=GREEN, stroke_width=6, buff=0.15)


class L13_S4_Depth(Base):
    def construct(self):
        hd = header("Depth controls overfitting")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 10, 2], [0, 10, 2], "carbon (wt%) x 10", "yield strength (a.u.)", 5.4, 4.0,
                        xnum=[0, 5, 10], ynum=[0, 5, 10])
        VGroup(ax, deco).move_to([-2.5, -0.8, 0])
        rng = np.random.default_rng(4)
        xs = np.sort(rng.uniform(0.3, 9.7, 24))
        ys = 2 + 0.6 * xs + rng.normal(0, 0.9, 24)
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.07, color=BLUE) for x, y in zip(xs, ys)])
        self.play(Create(ax), FadeIn(deco), FadeIn(dots))
        prev = None
        for depth, col in [(1, GREY), (3, GREEN), (8, RED)]:
            nleaf = min(2 ** depth, len(xs))
            mids = (xs[:-1] + xs[1:]) / 2
            cut = mids[np.linspace(0, len(mids) - 1, nleaf + 1)[1:-1].round().astype(int)] if nleaf < len(xs) else mids
            edges = np.concatenate([[xs[0]], cut, [xs[-1]]])
            segs = VGroup()
            for a, b in zip(edges[:-1], edges[1:]):
                m = (xs >= a) & (xs <= b)
                v = ys[m].mean() if m.any() else 0
                segs.add(Line(ax.c2p(a, v), ax.c2p(b, v), color=col, stroke_width=6))
            lab = T(f"depth {depth}", 28, col, "BOLD").move_to([3.4, 1.5, 0])
            if prev:
                self.play(ReplacementTransform(prev[0], segs), ReplacementTransform(prev[1], lab))
            else:
                self.play(Create(segs), FadeIn(lab))
            prev = (segs, lab)
            self.next_slide(notes={1: "A regression tree predicts the average in each leaf: a staircase. "
                                      "Depth 1 is one step: underfit.",
                                   3: "Depth 3: eight steps that follow the trend.",
                                   8: "Depth 8: almost one leaf per point. Training error near zero, test "
                                      "error worse: overfitting, exactly as in week 5."}[depth])
        tip = lines(["Limit max_depth or", "min_samples_leaf,", "choose them by CV"], 24, BLUE)
        tip.move_to([3.4, -0.6, 0])
        self.play(FadeIn(tip))
        self.next_slide()


class L13_S5_Wrap(Base):
    def construct(self):
        self.wrap(["A tree asks one yes/no question per split",
                   "It chooses the split with the lowest weighted Gini (or variance)",
                   "Deep trees memorise; limit depth and validate"],
                  "choose the best first split by Gini",
                  "random forests: many trees vote")


# =============================== Lecture 14 ===============================
class L14_S1_Title(Base):
    def construct(self):
        self.title("Random Forests:", "Many Trees Vote", 14, 7,
                   "One tree is unstable: change a few rows and you get a different tree. "
                   "Today we turn that weakness into a strength.")


class L14_S2_Average(Base):
    def construct(self):
        hd = header("Average many wobbly trees")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 10, 2], [0, 10, 2], "carbon (wt%) x 10", "strength (a.u.)", 6.4, 4.4,
                        xnum=[0, 5, 10], ynum=[0, 5, 10])
        VGroup(ax, deco).move_to([-1.5, -0.8, 0])
        rng = np.random.default_rng(8)
        xs = np.sort(rng.uniform(0.3, 9.7, 40))
        ys = 2 + 0.6 * xs + rng.normal(0, 1.0, 40)
        self.play(Create(ax), FadeIn(deco), FadeIn(VGroup(*[Dot(ax.c2p(x, y), radius=0.06, color=GREY) for x, y in zip(xs, ys)])))
        grid = np.linspace(0.3, 9.7, 200)
        preds = []
        trees = VGroup()
        for k in range(6):
            idx = rng.integers(0, 40, 40)
            bx, by = xs[idx], ys[idx]
            edges = np.sort(rng.choice(bx, 7, replace=False))
            edges = np.concatenate([[0.3], edges, [9.7]])
            p = np.zeros_like(grid)
            segs = VGroup()
            for a, b in zip(edges[:-1], edges[1:]):
                m = (bx >= a) & (bx <= b)
                v = by[m].mean() if m.any() else by.mean()
                p[(grid >= a) & (grid <= b)] = v
                segs.add(Line(ax.c2p(a, v), ax.c2p(b, v), color=ORANGE, stroke_width=3, stroke_opacity=0.7))
            preds.append(p)
            trees.add(segs)
        self.play(LaggedStart(*[Create(t) for t in trees], lag_ratio=0.3), run_time=3)
        self.next_slide(notes="Six trees, each trained on a different bootstrap sample. Each is a jumpy "
                              "staircase and they disagree.")
        mean = np.mean(preds, axis=0)
        curve = VGroup(*[Line(ax.c2p(grid[i], mean[i]), ax.c2p(grid[i + 1], mean[i + 1]), color=BLUE, stroke_width=7)
                         for i in range(len(grid) - 1)])
        lab = lines(["forest = average", "of the trees:", "smoother, lower", "variance"], 22, BLUE)
        lab.to_edge(RIGHT, buff=0.4).shift(UP * 1.0)
        self.play(Create(curve), FadeIn(lab), trees.animate.set_opacity(0.25), run_time=2)
        self.next_slide(notes="Their average is much smoother: the random wobbles cancel. This is bagging, "
                              "bootstrap aggregating.")


class L14_S3_Bootstrap(Base):
    def construct(self):
        hd = header("Each tree sees a bootstrap sample")
        self.play(FadeIn(hd))
        orig = VGroup(*[card(str(i), 0.9, 0.9, size=30) for i in range(1, 7)]).arrange(RIGHT, buff=0.25)
        ol = T("training steels", 24, GREY).next_to(orig, LEFT, buff=0.4)
        VGroup(ol, orig).next_to(hd, DOWN, buff=0.7)
        self.play(FadeIn(ol), FadeIn(orig))
        draw = [2, 2, 5, 1, 5, 6]
        samp = VGroup(*[card(str(i), 0.9, 0.9, size=30, fill=PALE, stroke=ORANGE) for i in draw]).arrange(RIGHT, buff=0.25)
        samp.next_to(orig, DOWN, buff=1.0).align_to(orig, LEFT)
        sl = T("tree 1 draws", 24, GREY).next_to(samp, LEFT, buff=0.4)
        self.play(FadeIn(sl))
        for k, c in zip(draw, samp):
            self.play(FadeIn(c, shift=DOWN * 0.3), orig[k - 1][0].animate.set_fill(PALE), run_time=0.45)
        self.next_slide(notes="Draw 6 rows with replacement: some appear twice, some never. On average about "
                              "63% of rows are unique.")
        oob = VGroup(orig[2], orig[3])
        hl = VGroup(*[Rectangle(width=1.0, height=1.0, color=GREEN, stroke_width=6).move_to(m) for m in oob])
        txt = lines(["Steels 3 and 4 were never drawn: out of bag.",
                     "Tree 1's error on them is a free validation score.",
                     "Each split also looks at a random subset of features,",
                     "so the trees disagree in useful ways."], 24)
        txt.next_to(samp, DOWN, buff=0.8).align_to(ol, LEFT)
        self.play(Create(hl), FadeIn(txt))
        self.next_slide(notes="Out-of-bag (OOB) error: each row is scored only by the trees that did not see it. "
                              "Random feature subsets stop every tree splitting on carbon first.")


class L14_S4_Votes(Base):
    def construct(self):
        hd = header("Five trees, one steel")
        self.play(FadeIn(hd))
        votes = [1450, 1520, 1610, 1380, 1540]
        ax, deco = axes([1300, 1700, 100], [0, 1, 1], "predicted yield strength (MPa)", "", 9.0, 1.0,
                        xnum=[1300, 1400, 1500, 1600, 1700])
        VGroup(ax, deco).move_to([0, 0.4, 0])
        self.play(Create(ax), FadeIn(deco))
        ds = VGroup()
        for i, v in enumerate(votes):
            d = Dot(ax.c2p(v, 0.5), radius=0.14, color=ORANGE)
            l = T(f"tree {i + 1}", 18, GREY).next_to(d, UP if i % 2 == 0 else DOWN, buff=0.15)
            ds.add(VGroup(d, l))
        self.play(LaggedStart(*[FadeIn(d) for d in ds], lag_ratio=0.3))
        self.next_slide(notes="Same numbers as the worksheet.")
        m = Line(ax.c2p(1500, -0.3), ax.c2p(1500, 1.3), color=BLUE, stroke_width=8)
        band = Rectangle(width=ax.c2p(1588, 0)[0] - ax.c2p(1412, 0)[0], height=1.2, fill_color=BLUE,
                         fill_opacity=0.12, stroke_width=0).move_to(ax.c2p(1500, 0.5))
        res = lines(["forest prediction = mean = 1500 MPa",
                     "spread (std) = 88 MPa: a rough uncertainty for free",
                     "classification: majority vote, e.g. 3 of 5 = p 0.6"], 26)
        res[0].set_color(BLUE)
        res.next_to(ax, DOWN, buff=1.0)
        self.play(Create(m), FadeIn(band), FadeIn(res))
        self.next_slide(notes="The disagreement between trees tells you how sure the forest is. We use this "
                              "spread again in week 16 to choose the next experiment.")


class L14_S5_Importance(Base):
    def construct(self):
        hd = header("Which features matter? Shuffle and see")
        self.play(FadeIn(hd))
        cols = ["C", "Co", "Ni", "Mo", "Ti"]
        t = table([cols] + [["0.12", "8.1", "18.2", "4.9", "0.4"], ["0.25", "12.3", "17.8", "3.1", "1.1"],
                            ["0.05", "9.0", "18.5", "5.0", "0.2"]], 1.1, 0.55, 22)
        t.next_to(hd, DOWN, buff=0.5).to_edge(LEFT, buff=0.7)
        self.play(FadeIn(t))
        hl = Rectangle(width=1.15, height=t.height + 0.1, color=RED, stroke_width=6).move_to(VGroup(*[r[0] for r in t]))
        sh = T("shuffle the C column", 24, RED).next_to(t, DOWN, buff=0.3).align_to(t, LEFT)
        self.play(Create(hl), FadeIn(sh))
        new = VGroup(*[T(v, 22).move_to(t[r][0]) for r, v in zip([1, 2, 3], ["0.05", "0.12", "0.25"])])
        self.play(*[ReplacementTransform(t[r][0][1], n) for r, n in zip([1, 2, 3], new)], run_time=1.2)
        self.next_slide(notes="Permutation importance: break the link between one feature and the target by "
                              "shuffling it, then measure how much worse the model gets.")
        imp = [0.34, 0.18, 0.14, 0.12, 0.09]
        bars = VGroup()
        for i, (n, v) in enumerate(zip(cols, imp)):
            r = Rectangle(width=v * 9, height=0.42, fill_color=BLUE, fill_opacity=1, stroke_width=0)
            l = T(n, 22).next_to(r, LEFT, buff=0.2)
            bars.add(VGroup(l, r))
        bars.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        for g in bars:
            g[1].align_to(bars[0][1], LEFT)
            g[0].next_to(g[1], LEFT, buff=0.2)
        bars.to_edge(RIGHT, buff=0.5).shift(UP * 0.4)
        bl = T("drop in R² when shuffled", 20, GREY).next_to(bars, UP, buff=0.2)
        self.play(FadeIn(bl), LaggedStart(*[GrowFromEdge_(g) for g in bars], lag_ratio=0.2))
        warn = lines(["Ni and Co are correlated (r = 0.9): they share importance.",
                      "Low importance is not the same as irrelevant."], 22, RED)
        warn.to_edge(DOWN, buff=0.5).to_edge(LEFT, buff=0.7)
        self.play(FadeIn(warn))
        self.next_slide(notes="Carbon tops the list, which matches metallurgy. Impurity-based importance "
                              "(the default feature_importances_) favours features with many split points; "
                              "permutation importance is more honest. Correlated features split the credit.")


def GrowFromEdge_(g):
    from manim import GrowFromEdge
    return GrowFromEdge(g, LEFT)


class L14_S6_Extrapolate(Base):
    def construct(self):
        hd = header("Forests cannot extrapolate")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 14, 2], [0, 14, 2], "carbon (wt%) x 10", "strength (a.u.)", 7.0, 4.4,
                        xnum=[0, 4, 8, 12], ynum=[0, 4, 8, 12])
        VGroup(ax, deco).move_to([-0.8, -0.8, 0])
        rng = np.random.default_rng(2)
        xs = np.sort(rng.uniform(0.5, 9.5, 30))
        ys = 1 + xs + rng.normal(0, 0.6, 30)
        self.play(Create(ax), FadeIn(deco), FadeIn(VGroup(*[Dot(ax.c2p(x, y), radius=0.06, color=GREY) for x, y in zip(xs, ys)])))
        truth = ax.plot(lambda x: 1 + x, x_range=[0, 14], color=GREEN, stroke_width=4)
        top = ys[-4:].mean()
        forest = VGroup(ax.plot(lambda x: 1 + x, x_range=[0.5, 9.5], color=BLUE, stroke_width=6),
                        Line(ax.c2p(9.5, top), ax.c2p(14, top), color=BLUE, stroke_width=6))
        self.play(Create(truth), Create(forest))
        gap = DashedLine(ax.c2p(13, top), ax.c2p(13, 14), color=RED, stroke_width=5)
        lab = lines(["beyond the training range", "the forest stays flat:", "it can only average", "values it has seen"], 22, RED)
        lab.move_to(ax.c2p(1.0, 12), aligned_edge=LEFT)
        self.play(Create(gap), FadeIn(lab))
        self.next_slide(notes="A forest never predicts above the strongest training steel. For discovery of "
                              "record-breaking materials this matters; linear models and physics-based "
                              "features extrapolate (sometimes badly), forests do not at all.")


class L14_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Bootstrap + random features + averaging = random forest",
                   "The trees' spread is a free uncertainty",
                   "Use permutation importance; watch correlated features"],
                  "average votes, find out-of-bag rows, read importances",
                  "comparing models fairly, and data leakage")
