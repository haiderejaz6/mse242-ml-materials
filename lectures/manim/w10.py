"""MSE-242 Week 10 decks: Lecture 17 (clustering), Lecture 18 (PCA)."""
from mse242 import *
from manim import ReplacementTransform, Rotate, Circle, DashedVMobject


# =============================== Lecture 17 ===============================
class L17_S1_Title(Base):
    def construct(self):
        self.title("Clustering:", "Finding Families", 17, 10,
                   "Welcome back after the mid-terms. No labels today: can the data organise itself?")


RNG = np.random.default_rng(17)
CEN = np.array([[1.5, 1.5], [6.0, 6.0], [7.0, 1.8]])
PTS = np.vstack([c + RNG.normal(0, 0.7, (14, 2)) for c in CEN])


class L17_S2_NoLabels(Base):
    def construct(self):
        hd = header("Features, but no target")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 9, 3], [0, 8, 2], "feature 1 (scaled)", "feature 2 (scaled)", 4.8, 4.6)
        plot_left(ax, deco, -2.8, -0.8)
        dots = VGroup(*[Dot(ax.c2p(*p), radius=0.08, color=GREY) for p in PTS])
        self.play(Create(ax), FadeIn(deco), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.02))
        uses = bullets(["families of similar", "materials", "outliers and data errors",
                        "explore a new dataset", "segment images (wk 11)"], 24)
        uses = bullets(["similar-material families", "outliers, data errors", "explore new data", "segment images (wk 11)"], 24)
        side(uses, ax, 0.7)
        self.play(LaggedStart(*[FadeIn(u) for u in uses], lag_ratio=0.3))
        self.next_slide(notes="Supervised learning had a y column. Here we only have X. Ask: how many groups do you see?")


class L17_S3_KMeans(Base):
    def construct(self):
        hd = header("k-means: assign, move, repeat")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 9, 3], [0, 8, 2], "feature 1", "feature 2", 4.8, 4.4)
        plot_left(ax, deco, -2.8, -0.6)
        cols = [BLUE, ORANGE, GREEN]
        dots = VGroup(*[Dot(ax.c2p(*p), radius=0.08, color=GREY) for p in PTS])
        self.play(Create(ax), FadeIn(deco), FadeIn(dots))
        c = np.array([[2.0, 6.5], [4.0, 4.0], [8.0, 6.5]])
        cm = VGroup(*[Star_(ax.c2p(*ci), col) for ci, col in zip(c, cols)])
        steps = lines(["1  place 3 centroids", "2  assign to nearest", "3  move to the mean", "4  repeat until stable"], 26)
        side(steps, ax, 0.6)
        self.play(FadeIn(cm), FadeIn(steps[0]))
        self.next_slide(notes="Start with three guesses (here deliberately poor).")
        for it in range(4):
            lab = np.argmin(((PTS[:, None, :] - c[None]) ** 2).sum(-1), 1)
            self.play(*[d.animate.set_color(cols[l]) for d, l in zip(dots, lab)], FadeIn(steps[1]), run_time=0.8)
            newc = np.array([PTS[lab == k].mean(0) if (lab == k).any() else c[k] for k in range(3)])
            self.play(*[m.animate.move_to(ax.c2p(*n)) for m, n in zip(cm, newc)], FadeIn(steps[2]), run_time=1.0)
            if it == 0:
                self.play(FadeIn(steps[3]))
            done = np.allclose(newc, c)
            c = newc
            self.next_slide(notes="Iteration %d. Points recolour to their nearest centroid, then centroids "
                                  "move to the mean of their points." % (it + 1))
            if done:
                break
        note = T("Scale features first: distance drives everything", 24, RED).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(note))
        self.next_slide()


def Star_(pos, col):
    from manim import Star
    return Star(5, outer_radius=0.22, color=INK, fill_color=col, fill_opacity=1, stroke_width=2).move_to(pos)


class L17_S4_ChooseK(Base):
    def construct(self):
        hd = header("How many clusters?")
        self.play(FadeIn(hd))
        ax, deco = axes([1, 8, 1], [0, 100, 25], "k", "inertia", 5.0, 3.6, xnum=list(range(1, 9)), ynum=[0, 50, 100])
        plot_left(ax, deco, -2.6, -0.6)
        vals = [100, 52, 22, 18, 15.5, 13.5, 12, 11]
        pts = [ax.c2p(k + 1, v) for k, v in enumerate(vals)]
        line = VGroup(*[Line(pts[i], pts[i + 1], color=BLUE, stroke_width=5) for i in range(7)])
        dots = VGroup(*[Dot(p, radius=0.07, color=BLUE) for p in pts])
        self.play(Create(ax), FadeIn(deco), Create(line), FadeIn(dots))
        self.ask("Which k would you choose, and why not k = 8,\nwhere inertia is lowest?", -3.3, notes="Let two students defend different answers.")
        elbow = Circle(radius=0.3, color=RED, stroke_width=5).move_to(pts[2])
        self.play(Create(elbow))
        txt = lines(["Inertia: sum of squared", "distances to centroids.", "It always falls as k grows.", "",
                     "Elbow: where the fall", "slows down (k = 3).", "",
                     "Silhouette (-1 to 1): is each", "point closer to its own", "cluster than the next?"], 22)
        side(txt, ax, 0.7)
        self.play(FadeIn(txt))
        self.next_slide(notes="With k = n every point is its own centroid and inertia is 0, so inertia alone cannot "
                              "choose k. Use the elbow, the silhouette, and what you will do with the clusters.")


class L17_S5_DBSCAN(Base):
    def construct(self):
        hd = header("DBSCAN grows clusters from dense cores")
        self.play(FadeIn(hd))
        rng = np.random.default_rng(5)
        t = np.linspace(0, np.pi, 26)
        moon = np.c_[3 + 2.2 * np.cos(t), 2 + 2.2 * np.sin(t)] + rng.normal(0, 0.12, (26, 2))
        blob = np.array([6.6, 1.5]) + rng.normal(0, 0.35, (12, 2))
        noise = np.array([[8.3, 4.6], [0.5, 4.2]])
        P = np.vstack([moon, blob, noise])
        ax, deco = axes([0, 9, 3], [0, 5.5, 2], "feature 1", "feature 2", 7.2, 3.8)
        plot_left(ax, deco, -1.0, -1.3)
        dots = VGroup(*[Dot(ax.c2p(*p), radius=0.08, color=GREY) for p in P])
        self.play(Create(ax), FadeIn(deco), FadeIn(dots))
        self.ask("k-means with k = 2: where would it cut? And the two lonely points?", 2.1,
                 notes="It would cut the curved cluster in two and push the lonely points into a cluster.")
        scale = ax.x_length / 9
        ring = Circle(radius=0.8 * scale, color=BLUE, stroke_width=4).move_to(ax.c2p(*moon[0]))
        self.play(Create(ring))
        for i in range(1, 26, 2):
            self.play(ring.animate.move_to(ax.c2p(*moon[i])), dots[i].animate.set_color(BLUE),
                      dots[i - 1].animate.set_color(BLUE), run_time=0.18)
        self.play(dots[25].animate.set_color(BLUE), FadeOut(ring))
        self.play(*[dots[26 + i].animate.set_color(ORANGE) for i in range(12)])
        self.play(*[dots[38 + i].animate.set_color(RED).scale(1.5) for i in range(2)])
        info = lines(["eps = radius, min_samples = 3", "blue, orange: clusters of any shape", "red: noise, belongs nowhere"], 22)
        info[2].set_color(RED)
        info.next_to(hd, DOWN, buff=0.3).align_to(hd, LEFT)
        self.play(FadeIn(info))
        self.next_slide(notes="k-means would cut the curved cluster in two and force the outliers into a cluster. "
                              "DBSCAN follows dense regions and labels lonely points as noise, which can be data "
                              "errors or genuinely unusual materials.")


class L17_S6_Check(Base):
    def construct(self):
        hd = header("Clusters are hypotheses, not facts")
        self.play(FadeIn(hd))
        cs = VGroup(card("cluster 1\nLiF, NaCl, KBr, CsI ...\nionic halides", 3.3, 1.8, size=22),
                    card("cluster 2\nFe2O3, NiO, Cr2O3 ...\ntransition-metal oxides", 3.3, 1.8, size=22, fill=PALE, stroke=ORANGE),
                    card("cluster 3\nNi3Al, CuZn, Fe3Al ...\nintermetallics", 3.3, 1.8, size=22, fill="#E3F1E4", stroke=GREEN))
        cs.arrange(RIGHT, buff=0.3).next_to(hd, DOWN, buff=0.6)
        self.play(LaggedStart(*[FadeIn(c) for c in cs], lag_ratio=0.3))
        q = bullets(["Look inside every cluster: does the chemistry make sense?",
                     "Run again with another seed: are clusters stable?",
                     "Colour by a property you did not use (band gap)"], 26)
        q.next_to(cs, DOWN, buff=0.6).align_to(hd, LEFT)
        self.play(LaggedStart(*[FadeIn(x) for x in q], lag_ratio=0.3))
        self.next_slide(notes="Illustrative cluster contents. In the notebook, list the 10 compounds nearest each "
                              "centroid and ask the class to name the cluster.")


class L17_S7_Wrap(Base):
    def construct(self):
        self.wrap(["k-means: assign to nearest centroid, move to the mean, repeat",
                   "Choose k with the elbow, silhouette and purpose",
                   "DBSCAN finds odd shapes and flags noise"],
                  "two k-means iterations by hand",
                  "PCA: a 2D map of 132 features")


# =============================== Lecture 18 ===============================
class L18_S1_Title(Base):
    def construct(self):
        self.title("PCA and", "Materials Maps", 18, 10,
                   "132 features cannot be plotted. PCA finds the few directions that matter most.")


RNG2 = np.random.default_rng(18)
Z = RNG2.normal(0, 1, (60, 2)) * [1.35, 0.42]
ANG = np.deg2rad(38)
R = np.array([[np.cos(ANG), -np.sin(ANG)], [np.sin(ANG), np.cos(ANG)]])
CLOUD = Z @ R.T


class L18_S2_Rotate(Base):
    def construct(self):
        hd = header("Rotate the axes to follow the spread")
        self.play(FadeIn(hd))
        ax, deco = axes([-4, 4, 2], [-3, 3, 1], "mean atomic radius (scaled)", "mean atomic volume (scaled)", 5.0, 4.4)
        plot_left(ax, deco, -2.4, -0.8)
        dots = VGroup(*[Dot(ax.c2p(*p), radius=0.07, color=BLUE) for p in CLOUD])
        self.play(Create(ax), FadeIn(deco), FadeIn(dots))
        self.next_slide(notes="Two strongly correlated Magpie features: they carry almost the same information.")
        o = ax.c2p(0, 0)
        u = ax.c2p(*(3.6 * R[:, 0])) - o
        v = ax.c2p(*(1.6 * R[:, 1])) - o
        pc1 = Arrow(o - u, o + u, color=RED, stroke_width=7, buff=0)
        pc2 = Arrow(o - v, o + v, color=ORANGE, stroke_width=7, buff=0)
        l1 = T("PC1", 26, RED, "BOLD").next_to(o + u, UP, buff=0.1)
        l2 = T("PC2", 26, ORANGE, "BOLD").next_to(o + v, LEFT, buff=0.1)
        self.play(GrowArrow(pc1), FadeIn(l1))
        self.play(GrowArrow(pc2), FadeIn(l2))
        txt = lines(["PC1: most spread", "PC2: next most,", "at 90 degrees", "", "PC1 keeps 90%", "of the variance"], 26)
        side(txt, ax, 0.6)
        self.play(FadeIn(txt))
        self.next_slide(notes="Worked example from the notes: correlation 0.8 gives eigenvalues 1.8 and 0.2, so "
                              "PC1 explains 90%.")
        d1 = R[:, 0]
        proj = VGroup(*[Dot(ax.c2p(*((p @ d1) * d1)), radius=0.07, color=RED) for p in CLOUD])
        self.play(*[ReplacementTransform(a.copy(), b) for a, b in zip(dots, proj)], dots.animate.set_opacity(0.25), run_time=2)
        self.next_slide(notes="Project every point onto PC1: two numbers become one, losing only the small "
                              "spread along PC2.")


class L18_S3_Scree(Base):
    def construct(self):
        hd = header("How many components? The scree plot")
        self.play(FadeIn(hd))
        ev = [45, 20, 10, 7, 5, 4, 3, 2]
        ax, deco = axes([0, 9, 1], [0, 100, 25], "component", "variance explained (%)", 5.4, 4.2,
                        xnum=list(range(1, 9)), ynum=[0, 25, 50, 75, 100])
        plot_left(ax, deco, -1.4, -0.8)
        self.play(Create(ax), FadeIn(deco))
        bars = VGroup(*[Rectangle(width=0.5, height=ax.c2p(0, v)[1] - ax.c2p(0, 0)[1], fill_color=BLUE,
                                  fill_opacity=1, stroke_width=0).move_to(ax.c2p(i + 1, v / 2)) for i, v in enumerate(ev)])
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.15))
        cum = np.cumsum(ev)
        cl = VGroup(*[Line(ax.c2p(i + 1, cum[i]), ax.c2p(i + 2, cum[i + 1]), color=ORANGE, stroke_width=5) for i in range(7)])
        self.play(Create(cl))
        txt = side(lines(["2 components: 65%", "4 components: 82%"], 24, ORANGE), ax, 0.3)
        self.play(FadeIn(txt))
        self.next_slide(notes="Same numbers as the worksheet. A 2D map shows 65% of the variation; a third is "
                              "hidden, so close points on the map may still differ.")


class L18_S4_Loadings(Base):
    def construct(self):
        hd = header("Loadings give the axes a meaning")
        self.play(FadeIn(hd))
        feats = ["EN range", "mean EN", "mean valence e", "mean radius", "mean melt T", "mean row"]
        ld = [0.55, 0.40, -0.50, -0.20, 0.05, -0.15]
        zero = Line(UP * 2.0, DOWN * 2.0, color=INK, stroke_width=3).move_to([0.5, -0.6, 0])
        rows = VGroup()
        for i, (f, v) in enumerate(zip(feats, ld)):
            y = 1.1 - i * 0.62
            r = Rectangle(width=abs(v) * 6, height=0.4, fill_color=BLUE if v > 0 else ORANGE, fill_opacity=1, stroke_width=0)
            r.move_to([0.5 + v * 3, y - 0.6, 0])
            lab = T(f, 22).move_to([-4.9, y - 0.6, 0], aligned_edge=LEFT)
            rows.add(VGroup(lab, r))
        cap = T("loading on PC1", 22, GREY).next_to(zero, UP, buff=0.15)
        self.play(Create(zero), FadeIn(cap), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.2))
        ends = VGroup(T("<- metallic", 26, ORANGE, "BOLD").move_to([-1.0, -3.4, 0]),
                      T("ionic ->", 26, BLUE, "BOLD").move_to([2.2, -3.4, 0]))
        self.play(FadeIn(ends))
        self.next_slide(notes="High PC1: large electronegativity range and mean electronegativity, few valence "
                              "electrons. So PC1 reads as 'ionic vs metallic'. Wide-gap insulators sit at high PC1.")


class L18_S5_Map(Base):
    def construct(self):
        hd = header("A materials map, and its limits")
        self.play(FadeIn(hd))
        rng = np.random.default_rng(9)
        groups = [((-2.0, 0.5), 0.0, ORANGE), ((1.0, -0.8), 1.5, GREEN), ((2.6, 1.0), 5.0, BLUE)]
        ax, deco = axes([-4, 4, 2], [-3, 3, 1], "PC1 (ionic ->)", "PC2", 5.2, 4.2)
        plot_left(ax, deco, -2.6, -0.8)
        self.play(Create(ax), FadeIn(deco))
        ds = VGroup()
        for (cx, cy), gap, col in groups:
            for p in rng.normal([cx, cy], 0.6, (15, 2)):
                ds.add(Dot(ax.c2p(*p), radius=0.07, color=col))
        self.play(LaggedStart(*[FadeIn(d) for d in ds], lag_ratio=0.01))
        key = lines(["colour = band gap", "orange: metals", "green: ~1.5 eV", "blue: wide gap"], 22)
        key[1].set_color(ORANGE); key[2].set_color(GREEN); key[3].set_color(BLUE)
        side(key, ax, 0.6)
        self.play(FadeIn(key))
        self.next_slide(notes="Colour the map by a property PCA never saw. If the colours separate, the features "
                              "carry information about that property.")
        warn = lines(["t-SNE / UMAP:", "pretty clusters, but", "gaps and sizes", "mean nothing"], 24, RED)
        warn.next_to(key, DOWN, buff=0.6).align_to(key, LEFT)
        side(warn, ax, 0.6); warn.next_to(key, DOWN, buff=0.6).align_to(key, LEFT)
        self.play(FadeIn(warn))
        self.next_slide(notes="Use PCA to look at global structure; use t-SNE only for local neighbourhoods. "
                              "Always scale before PCA.")


class L18_S6_Wrap(Base):
    def construct(self):
        self.wrap(["PCA rotates to the directions of most variance",
                   "Scree plot: how many components to keep",
                   "Loadings name the axes; colour the map by a property"],
                  "read a scree plot and a loading plot",
                  "computer vision: images are arrays of numbers")
