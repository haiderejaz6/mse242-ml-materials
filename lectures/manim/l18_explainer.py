"""MSE-242 Lecture 18: PCA and materials maps, as a concept explainer (real band-gap features)."""
import warnings

from bandgap_data import load
from explainer import *
from explainer import Explainer

warnings.filterwarnings("ignore")

NAMES = ["mean Row", "mean Number", "mean CovalentRadius", "mean MeltingT", "mean Column", "range Electronegativity",
         "mean Electronegativity"]


class L18_PCA(Explainer):
    def construct(self):
        self.ns["X"], self.ns["gap"], _ = load()
        self.ns.update(np=np)
        self.title("PCA and", "Materials Maps", 18, 10,
                   "132 features cannot be plotted. PCA finds the few directions that matter most. Today we map all 4,604 "
                   "compounds and ask how far the map can be trusted.")
        self.rotate()
        self.scree()
        self.loadings()
        self.map()
        self.closing(["PCA rotates to the directions of most variance",
                      "Scree plot: how much a map keeps, and how much it hides",
                      "Loadings name the axes; colour the map by a property"],
                     "read a scree plot and a loading plot", "computer vision: images are arrays of numbers")

    # ------------------------------------------------------------ 1
    def rotate(self):
        self.concept("1  Rotate the axes to follow the spread", [
            "Many features say nearly the same thing.",
            "PCA turns the axes so that <b>PC1</b> follows the largest spread.",
            "PC2 takes the next largest, at 90 degrees to PC1.",
        ], notes="No labels are used. PCA only looks at the features.")
        from sklearn.preprocessing import StandardScaler
        two = StandardScaler().fit_transform(self.ns["X"][["mean CovalentRadius", "mean Electronegativity"]])
        keep = np.random.default_rng(1).choice(len(two), 160, replace=False)

        def cloud():
            g = plot([-3, 3, 1], [-3, 3, 1], "mean atomic radius (scaled)", "", w=3.2, h=3.2)
            g.add(T("electronegativity (scaled)", 18, GREY).rotate(np.pi / 2).next_to(g.ax, LEFT, buff=0.15))
            g.add(*[Dot(g.ax.c2p(*np.clip(p, -3, 3)), radius=0.045, color=BLUE, fill_opacity=0.6) for p in two[keep]])
            return g

        def turn(v):
            c, var = self.ns["pca"].components_, self.ns["pca"].explained_variance_
            out, o = [], v.ax.c2p(0, 0)
            for d, s, col, name in ((c[0], var[0], RED, "PC1"), (c[1], var[1], ORANGE, "PC2")):
                tip = v.ax.c2p(*(d * 2.0 * np.sqrt(s))) - o
                out += [GrowArrow(Arrow(o - tip, o + tip, color=col, stroke_width=6, buff=0)),
                        FadeIn(T(f"{name}: spread {s:.2f}", 22, col, "BOLD").next_to(v.ax, RIGHT, buff=0.4)
                               .shift(UP * (0.6 if name == "PC1" else 0.1)))]
            return out

        self.chunk('''
            from sklearn.decomposition import PCA
            from sklearn.preprocessing import StandardScaler
            two = X[["mean CovalentRadius", "mean Electronegativity"]]
            pca = PCA().fit(StandardScaler().fit_transform(two))
            print("spread:", pca.explained_variance_.round(2))
            print("share: ", pca.explained_variance_ratio_.round(2))
        ''', kind="predict", prompt="Large atoms tend to have low electronegativity. If we keep one axis instead of two, how much is lost?",
            visual=cloud, after=turn, notes="160 of the 4,604 compounds are drawn. Let students show the long direction with an arm.",
            answer_notes="The spread along an axis is its eigenvalue: the variance of the points along that direction. "
                         "Two scaled features always add up to about 2. PC1 has 1.83 of it, so one number per compound "
                         "keeps about 91% and we lose 9%.")

    # ------------------------------------------------------------ 2
    def scree(self):
        self.concept("2  How much does a map keep?", [
            "With 132 features, PCA gives up to 132 components.",
            "Each one keeps a share of the total spread.",
            "A flat map shows only the <b>first two</b>.",
        ], notes="The scree plot shows the share of each component, from largest to smallest.")

        def bars(ratio, n=10, top=100):
            def build():
                r = ratio() * 100
                g = plot([0, n + 1, 1], [0, top, top / 4], "component", "share kept (%)", xnum=list(range(1, n + 1)),
                         ynum=[0, top / 2, top], w=7.6, h=1.9)
                g.bars = VGroup(*[Rectangle(width=0.4, height=max(0.02, g.ax.c2p(0, r[i])[1] - g.ax.c2p(0, 0)[1]), fill_color=BLUE,
                                            fill_opacity=1, stroke_width=0).move_to(g.ax.c2p(i + 1, 0), aligned_edge=DOWN)
                                  for i in range(n)])
                g.add(g.bars)
                g.r = r
                return g
            return build

        def total(v):
            c = np.cumsum(v.r)
            return [Create(polyline(v.ax, range(1, 11), c[:10], ORANGE)),
                    FadeIn(T("orange: running total", 20, ORANGE).next_to(v.ax.c2p(10, c[9]), UP, buff=0.15).shift(LEFT * 1.2))]

        self.chunk('''
            Z = StandardScaler().fit_transform(X)
            pca = PCA().fit(Z)
            share = pca.explained_variance_ratio_
            print("first two:", f"{share[:2].sum():.0%}")
            print("needed for 80%:", (share.cumsum() < 0.8).sum() + 1)
        ''', kind="predict", prompt="All 132 features, scaled. How much of the spread will a two-dimensional map show?",
            visual=bars(lambda: self.ns["share"]), after=total,
            notes="Take guesses: 90, 60 or 30 percent.",
            answer_notes="31%. A two-dimensional map of our compounds hides more than two thirds of the variation. We need 16 "
                         "components for 80%. Points that look close on the map can still be very different.")
        self.chunk('''
            raw = PCA().fit(X)          # forgot to scale
            share_raw = raw.explained_variance_ratio_
            print("first two:", f"{share_raw[:2].sum():.0%}")
            top = np.abs(raw.components_[0]).argsort()[::-1][:3]
            print(list(X.columns[top]))
        ''', kind="bug", prompt="Without scaling, two components keep over 90 percent. A better map, or a mistake?",
            visual=bars(lambda: self.ns["share_raw"]), notes="Half the class argues for 'better', half for 'mistake'. Then click for the "
                                                             "features behind PC1.",
            answer_notes="A mistake. PC1 is built from melting-temperature columns, because kelvin values run into the thousands. "
                         "PCA has found the feature with the biggest units, not the most important chemistry. Always scale first.")

    # ------------------------------------------------------------ 3
    def loadings(self):
        self.concept("3  Loadings give the axes a meaning", [
            "PC1 is a recipe: so much of each original feature.",
            "The amounts are called <b>loadings</b>.",
            "Read the largest ones, then give the axis a <b>chemical name</b>.",
        ], notes="Same idea as naming a factor in a mixture design.")

        def bars():
            c = self.ns["Pc1"]
            g = VGroup()
            for i, n in enumerate(NAMES):
                y = -0.36 * i
                v = c[n]
                r = Rectangle(width=abs(v) * 13, height=0.26, fill_color=BLUE if v > 0 else ORANGE, fill_opacity=1, stroke_width=0)
                r.move_to([1.0, y, 0], aligned_edge=LEFT if v > 0 else RIGHT)
                g.add(VGroup(T(n, 19).move_to([-5.6, y, 0], aligned_edge=LEFT), r))
            g.add(Line([1.0, 0.25, 0], [1.0, -0.36 * len(NAMES) + 0.1, 0], color=INK, stroke_width=3))
            return g

        self.ns["NAMES"] = NAMES
        import pandas as pd
        self.ns["pd"] = pd

        def name_it(v):
            a = T("heavy, large atoms", 22, BLUE, "BOLD")
            b = T("electronegative, ionic", 22, ORANGE, "BOLD")
            return [FadeIn(VGroup(b, a).arrange(RIGHT, buff=0.4).move_to(self.out_box.get_right() + LEFT * 0.3, aligned_edge=RIGHT))]

        self.chunk('''
            Pc1 = pd.Series(pca.components_[0], X.columns)
            print("row", Pc1["mean Row"].round(2))
            print("EN ", Pc1["mean Electronegativity"].round(2))
        ''', kind="tps", prompt="Seven of the 132 loadings on PC1. Give this axis a chemical name for each end.",
            visual=bars, after=name_it, notes="The picture appears with the numbers. Pairs, one minute, then collect names on the board.",
            answer_notes="High PC1: heavy atoms from low rows of the periodic table, with large radii. Low PC1: electronegative, ionic "
                         "compounds such as oxides and fluorides. The sign is arbitrary: PCA may flip an axis without changing anything.")

    # ------------------------------------------------------------ 4
    def map(self):
        self.concept("4  A map of 4,604 compounds", [
            "Colour the map with a property that PCA <b>never saw</b>.",
            "If the colours separate, the features know about that property.",
            "If they mix, two dimensions are not enough to show it.",
        ], notes="We colour by the band gap listed in the table (0 eV means listed as a metal).")
        pick = np.random.default_rng(3).choice(len(self.ns["gap"]), 450, replace=False)

        def scatter():
            P, gap = self.ns["P"], self.ns["gap"].to_numpy()
            g = plot([-12, 12, 6], [-10, 12, 6], "PC1  (heavy atoms to the right)", "PC2", w=6.8, h=2.9)
            for i in pick[np.argsort(gap[pick])]:
                col = ORANGE if gap[i] == 0 else GREEN if gap[i] <= 3 else BLUE
                g.add(Dot(g.ax.c2p(*np.clip(P[i], -11.5, 11.5)), radius=0.05, color=col, fill_opacity=0.7))
            g.add(lines(["metal", "up to 3 eV", "above 3 eV"], 20).next_to(g.ax, RIGHT, buff=0.25))
            for t, col in zip(g[-1], (ORANGE, GREEN, BLUE)):
                t.set_color(col)
            return g

        self.chunk('''
            P = pca.transform(Z)[:, :2]
            left = P[:, 0] < np.quantile(P[:, 0], 0.1)
            right = P[:, 0] > np.quantile(P[:, 0], 0.9)
            print("mean gap, far left: ", round(gap[left].mean(), 2), "eV")
            print("mean gap, far right:", round(gap[right].mean(), 2), "eV")
        ''', kind="predict", prompt="PC1 runs from ionic (left) to heavy atoms (right). On which side are the wide gaps?",
            visual=scatter, notes="Use chemistry: which end holds oxides and fluorides?",
            answer_notes="The far left. Wide-gap compounds gather there, although PCA never saw a gap. But metals and "
                         "semiconductors overlap in the middle: the map shows a trend, not a boundary.")

        def two_maps():
            from sklearn.manifold import TSNE
            Z, gap = self.ns["Z"][pick], self.ns["gap"].to_numpy()[pick]
            g = VGroup()
            for perp in (5, 60):
                Y = TSNE(perplexity=perp, random_state=0, init="pca").fit_transform(Z)
                Y = (Y - Y.min(0)) / (Y.max(0) - Y.min(0))
                box = Square(3.3, stroke_color=GREY)
                pts = VGroup(*[Dot(box.get_corner(DOWN + LEFT) + [0.15 + 3 * a, 0.15 + 3 * b, 0], radius=0.04, fill_opacity=0.8,
                                   color=ORANGE if e == 0 else GREEN if e <= 3 else BLUE) for (a, b), e in zip(Y, gap)])
                g.add(VGroup(box, pts, T(f"perplexity {perp}", 20, GREY).next_to(box, DOWN, buff=0.12)))
            return g.arrange(RIGHT, buff=0.8)

        def warn(v):
            self.play(FadeIn(lines(["Same compounds, same method, one setting changed.",
                                    "Neighbours mean something; distances between islands do not."], 24, RED).next_to(v, DOWN, buff=0.25)))

        self.question("cold", "Another map method, t-SNE. Which of these two maps shows the true clusters?", two_maps, warn,
                      notes="Both are real t-SNE maps of the same 450 compounds. Let students vote.",
                      answer_notes="Neither. Perplexity is a setting you choose, and the islands change with it. t-SNE keeps close "
                                   "neighbours together but the size of a cluster and the gap between clusters mean nothing. Use PCA for "
                                   "the overall picture and t-SNE only for local neighbourhoods.")
