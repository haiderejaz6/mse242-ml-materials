"""MSE-242 Week 11 decks: Lecture 19 (images as arrays), Lecture 20 (segmentation)."""
from mse242 import *
from manim import ImageMobject, ReplacementTransform, SurroundingRectangle, Group


def micro(n=96, seed=1, phases=2, grad=0.0, noise=18):
    """Synthetic micrograph: smooth random field thresholded into phases, plus noise."""
    rng = np.random.default_rng(seed)
    f = rng.normal(size=(n, n))
    k = np.exp(-0.5 * (np.arange(-8, 9) / 3.0) ** 2); k /= k.sum()
    for ax_ in (0, 1):
        f = np.apply_along_axis(lambda r: np.convolve(r, k, mode="same"), ax_, f)
    q = np.quantile(f, [0.7] if phases == 2 else [0.45, 0.78])
    lab = np.digitize(f, q)
    levels = [60, 200] if phases == 2 else [50, 130, 215]
    img = np.array(levels)[lab].astype(float)
    img += rng.normal(0, noise, img.shape)
    img += grad * (np.linspace(-1, 1, n)[None, :] * 60)
    return np.clip(img, 0, 255).astype(np.uint8), lab


def im(arr, h=3.6):
    rgb = np.dstack([arr] * 3) if arr.ndim == 2 else arr
    rgba = np.dstack([rgb, np.full(rgb.shape[:2], 255)]).astype(np.uint8)
    m = ImageMobject(rgba)
    m.set_resampling_algorithm(0)
    m.height = h
    return m


# =============================== Lecture 19 ===============================
class L19_S1_Title(Base):
    def construct(self):
        self.title("Images as Arrays", "of Numbers", 19, 11,
                   "A micrograph is just a table of numbers. Everything we learned about tables now applies to images.")


class L19_S2_Pixels(Base):
    def construct(self):
        hd = header("Zoom in until you see numbers")
        self.play(FadeIn(hd))
        img, _ = micro(96, 3)
        m = im(img, 4.6).move_to([-2.8, -0.8, 0])
        self.play(FadeIn(m))
        box = Square(4.6 * 6 / 96, color=RED, stroke_width=4).move_to(m.get_corner(UP + LEFT) + (DOWN + RIGHT) * 4.6 * 3.5 / 96 * 6)
        self.play(Create(box))
        r0 = 30; c0 = 40
        box.move_to(m.get_corner(UP + LEFT) + RIGHT * 4.6 * (c0 + 3) / 96 + DOWN * 4.6 * (r0 + 3) / 96)
        patch = img[r0:r0 + 6, c0:c0 + 6]
        cells = VGroup()
        for i in range(6):
            for j in range(6):
                v = int(patch[i, j])
                sq = Square(0.62, fill_color="#%02x%02x%02x" % (v, v, v), fill_opacity=1, stroke_color=GREY, stroke_width=1)
                sq.move_to([j * 0.62, -i * 0.62, 0])
                cells.add(VGroup(sq, T(str(v), 16, INK if v > 120 else "#FFFFFF").move_to(sq)))
        cells.move_to([2.6, -0.6, 0])
        self.play(ReplacementTransform(box.copy(), cells), run_time=1.5)
        info = lines(["8-bit greyscale:", "0 = black, 255 = white"], 22).next_to(cells, UP, buff=0.3)
        self.play(FadeIn(info))
        self.next_slide(notes="Synthetic two-phase micrograph. Each pixel is one number. A 1024 x 1024 image is about a "
                              "million numbers, about 1 MB in 8-bit greyscale. Colour adds a third axis of three channels.")
        sb = lines(["Scale bar: 10 µm = 200 px", "so 1 px = 0.05 µm"], 22, BLUE).next_to(cells, DOWN, buff=0.3)
        self.play(FadeIn(sb))
        self.next_slide(notes="The scale bar turns pixel counts into real lengths and areas.")


class L19_S3_Histogram(Base):
    def construct(self):
        hd = header("Two phases give two peaks")
        self.play(FadeIn(hd))
        img, lab = micro(96, 3)
        m = im(img, 3.4).move_to([-3.4, 0.6, 0])
        self.play(FadeIn(m))
        hist, edges = np.histogram(img, bins=32, range=(0, 256))
        ax, deco = axes([0, 256, 64], [0, hist.max() * 1.1, hist.max()], "brightness", "pixels", 5.0, 3.0,
                        xnum=[0, 128, 255])
        g = VGroup(ax, deco).move_to([2.3, 0.6, 0])
        bars = VGroup(*[Rectangle(width=5.0 / 32 * 0.9, height=max(0.01, ax.c2p(0, h)[1] - ax.c2p(0, 0)[1]),
                                  fill_color=GREY, fill_opacity=1, stroke_width=0).move_to(ax.c2p(edges[i] + 4, h / 2))
                        for i, h in enumerate(hist)])
        self.play(Create(ax), FadeIn(deco), FadeIn(bars))
        self.next_slide(notes="The histogram counts pixels at each brightness. Dark matrix and bright phase form two peaks.")
        prev = None
        for th in [180, 90, 130]:
            seg = np.where(img >= th, 255, 0).astype(np.uint8)
            sm = im(seg, 3.4).move_to([-3.4, -2.6, 0]) if False else im(seg, 3.0).move_to([-3.4, -2.3, 0])
            ln = DashedLine(ax.c2p(th, 0), ax.c2p(th, hist.max() * 1.1), color=RED, stroke_width=5)
            frac = (img >= th).mean()
            tx = lines([f"threshold {th}", f"bright fraction {frac * 100:.0f}%"], 24).move_to([2.3, -2.2, 0])
            tx[0].set_color(RED)
            if prev is None:
                m.generate_target()
                self.play(m.animate.scale(3.0 / 3.4).move_to([-3.4, 1.2, 0]))
                self.play(Create(ln), FadeIn(sm), FadeIn(tx))
            else:
                self.play(ReplacementTransform(prev[0], ln), FadeOut(prev[1]), FadeIn(sm), ReplacementTransform(prev[2], tx))
            prev = (ln, sm, tx)
            self.next_slide(notes={180: "Too high: we lose the edges of the bright phase.",
                                   90: "Too low: noise in the dark phase becomes bright speckle.",
                                   130: "In the valley between the peaks: a clean split. The fraction depends on "
                                        "where you put it."}[th])


class L19_S4_Otsu(Base):
    def construct(self):
        hd = header("Otsu's method chooses the threshold for you")
        self.play(FadeIn(hd))
        img, _ = micro(96, 3)
        v = img.ravel().astype(float)
        ths = np.arange(20, 240, 4)
        wv = []
        for t in ths:
            a, b = v[v < t], v[v >= t]
            wv.append((a.size * a.var() + b.size * b.var()) / v.size if a.size and b.size else np.nan)
        wv = np.array(wv)
        ax, deco = axes([0, 256, 64], [0, np.nanmax(wv) * 1.05, 1000], "threshold", "within-group spread", 5.2, 3.6,
                        xnum=[0, 128, 255])
        plot_left(ax, deco, -2.4, -0.8)
        pts = [ax.c2p(t, w) for t, w in zip(ths, wv)]
        curve = VGroup(*[Line(pts[i], pts[i + 1], color=BLUE, stroke_width=5) for i in range(len(pts) - 1)])
        self.play(Create(ax), FadeIn(deco), Create(curve))
        best = ths[np.nanargmin(wv)]
        d = Dot(ax.c2p(best, np.nanmin(wv)), radius=0.12, color=RED)
        txt = lines(["Try every threshold.", "Keep the one where each", "group is most uniform.", "",
                     f"Here: {best}", "", "Assumes two peaks;", "fails with uneven light", "or three phases."], 24)
        txt[4].set_color(RED)
        side(txt, ax, 0.5)
        self.play(FadeIn(d, scale=2), FadeIn(txt))
        self.next_slide(notes="Otsu (1979) minimises the within-class variance, equivalently maximises the "
                              "between-class variance. skimage.filters.threshold_otsu does it in one line.")


class L19_S5_Filter(Base):
    def construct(self):
        hd = header("Smooth first: a 3 x 3 window slides")
        self.play(FadeIn(hd))
        vals = np.full((5, 5), 50); vals[2, 2] = 250; vals[0, 4] = 60; vals[4, 0] = 40
        cells = VGroup()
        for i in range(5):
            for j in range(5):
                v = int(vals[i, j])
                sq = Square(0.8, fill_color="#%02x%02x%02x" % (v, v, v), fill_opacity=1, stroke_color=GREY, stroke_width=1)
                sq.move_to([j * 0.8, -i * 0.8, 0])
                cells.add(VGroup(sq, T(str(v), 20, INK if v > 120 else "#FFFFFF").move_to(sq)))
        cells.move_to([-2.6, -0.8, 0])
        self.play(FadeIn(cells))
        win = Square(2.4, color=RED, stroke_width=6).move_to(cells[0])
        win.shift(RIGHT * 0.8 + DOWN * 0.8)
        self.play(Create(win))
        for (i, j) in [(1, 2), (1, 3), (2, 1), (2, 2)]:
            self.play(win.animate.move_to(cells[i * 5 + j]), run_time=0.5)
        self.ask("Centre 250,\neight neighbours 50.\nThe average is ?", 0.4, 3.0, 4.2, notes="Half a minute of arithmetic.")
        res = lines(["centre pixel 250 with eight 50s:", "(250 + 8 x 50) / 9 = 72", "", "speckle gone, edges blur a little",
                     "", "a filter = a small grid of weights", "week 14: the network learns them"], 24)
        res[1].set_color(RED); res[6].set_color(BLUE)
        side(res, cells, 0.6)
        self.play(FadeIn(res))
        self.next_slide(notes="A mean filter replaces each pixel by the average of its 3 x 3 neighbourhood. Gaussian "
                              "filters weight the centre more. The sliding window is exactly a convolution, the idea "
                              "behind CNNs in week 14.")


class L19_S6_Contrast(Base):
    def construct(self):
        hd = header("Know what your contrast means")
        self.play(FadeIn(hd))
        cs = VGroup(card("SEM secondary electrons\nmostly topography:\nedges and etched pits glow", 4.8, 1.9, size=24),
                    card("SEM backscattered electrons\nmostly atomic number:\nheavy phases are bright", 4.8, 1.9, size=24, fill=PALE, stroke=ORANGE))
        cs.arrange(RIGHT, buff=0.4).next_to(hd, DOWN, buff=0.6)
        self.play(FadeIn(cs))
        b = bullets(["Bright does not always mean the same phase", "Etching, polishing and lighting change brightness",
                     "Check a segmentation against a known sample first"], 26)
        b.next_to(cs, DOWN, buff=0.6).align_to(hd, LEFT)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="Before any ML on images, ask what physical signal the brightness measures.")


class L19_S7_Wrap(Base):
    def construct(self):
        self.wrap(["An image is an array: rows x columns (x channels)",
                   "The histogram shows phases; a threshold splits them",
                   "Smooth to remove speckle; Otsu picks the threshold"],
                  "threshold a 6 x 6 pixel grid by hand",
                  "segmenting real steel micrographs with k-means")


# =============================== Lecture 20 ===============================
class L20_S1_Title(Base):
    def construct(self):
        self.title("Segmenting", "Microstructures", 20, 11,
                   "From a picture to a number a metallurgist cares about: the phase fraction.")


class L20_S2_Cluster(Base):
    def construct(self):
        hd = header("Pixels are data points: cluster them")
        self.play(FadeIn(hd))
        img, lab = micro(80, 7, phases=3)
        m = im(img, 3.6).move_to([-3.2, 0.2, 0])
        self.play(FadeIn(m))
        nl = Line(LEFT * 2.6, RIGHT * 2.6, color=GREY).move_to([2.4, 1.2, 0])
        nt = VGroup(T("0", 20, GREY).next_to(nl, DOWN, buff=0.1).align_to(nl, LEFT),
                    T("255", 20, GREY).next_to(nl, DOWN, buff=0.1).align_to(nl, RIGHT),
                    T("brightness", 20, GREY).next_to(nl, DOWN, buff=0.1))
        rng = np.random.default_rng(0)
        samp = rng.choice(img.ravel(), 120)
        dots = VGroup(*[Dot(nl.point_from_proportion(v / 255) + UP * rng.uniform(0.1, 0.9), radius=0.05, color=GREY) for v in samp])
        self.play(Create(nl), FadeIn(nt), FadeIn(dots))
        self.next_slide(notes="Each pixel is a point with one feature, its brightness. Run k-means from week 10.")
        cols = [ORANGE, GREEN, BLUE]
        cen = np.sort(np.array([np.mean(samp[samp < 90]), np.mean(samp[(samp >= 90) & (samp < 170)]), np.mean(samp[samp >= 170])]))
        k3 = np.argmin(np.abs(samp[:, None] - cen[None]), 1)
        self.play(*[d.animate.set_color(cols[k]) for d, k in zip(dots, k3)])
        full = np.argmin(np.abs(img.ravel()[:, None] - cen[None]), 1).reshape(img.shape)
        rgb = np.array([[217, 130, 43], [46, 125, 50], [11, 61, 145]], dtype=np.uint8)[full]
        seg = im(rgb, 3.6).move_to([2.4, -1.4, 0])
        self.play(FadeIn(seg))
        fr = [(full == k).mean() for k in range(3)]
        tx = T(f"k = 3:  {fr[0]*100:.0f}% / {fr[1]*100:.0f}% / {fr[2]*100:.0f}%", 24).next_to(m, DOWN, buff=0.4)
        self.play(FadeIn(tx))
        self.next_slide(notes="k = 2 would reproduce a single threshold. k = 3 separates three phases that no single "
                              "threshold can. Count pixels per cluster to get area fractions.")


class L20_S3_Fraction(Base):
    def construct(self):
        hd = header("Phase fraction, with an honest spread")
        self.play(FadeIn(hd))
        f = lines(["phase fraction = pixels in the phase / all pixels",
                   "1,000 x 1,000 px at 0.05 µm/px = 50 x 50 µm",
                   "230,000 bright pixels -> 23% by area"], 26)
        under(f, hd, 0.4)
        self.play(FadeIn(f))
        vals = [23, 25, 21, 24, 22]
        ims = Group()
        for i, v in enumerate(vals):
            img, _ = micro(48, 20 + i)
            g = Group(im(img, 1.6), T(f"{v}%", 24, BLUE, "BOLD"))
            g[1].next_to(g[0], DOWN, buff=0.15)
            ims.add(g)
        ims.arrange(RIGHT, buff=0.3).next_to(f, DOWN, buff=0.5).set_x(0)
        self.play(LaggedStart(*[FadeIn(g) for g in ims], lag_ratio=0.2))
        res = T("five fields: 23 ± 1.6%  (mean ± std)", 28, INK, "BOLD").next_to(ims, DOWN, buff=0.4).set_x(0)
        st = T("Area fraction estimates volume fraction (Delesse).", 22, GREY).next_to(res, DOWN, buff=0.25).set_x(0)
        self.play(FadeIn(res), FadeIn(st))
        self.next_slide(notes="One image can sit on a band or a cluster. Several fields give a mean and a spread, "
                              "the same habit as cross-validation folds.")


class L20_S4_Fails(Base):
    def construct(self):
        hd = header("When pixel clustering fails")
        self.play(FadeIn(hd))
        img, _ = micro(80, 3, grad=1.0)
        seg = np.where(img >= 130, 255, 0).astype(np.uint8)
        a = im(img, 3.0); b = im(seg, 3.0)
        g = Group(a, b).arrange(RIGHT, buff=0.5).next_to(hd, DOWN, buff=0.5).to_edge(LEFT, buff=0.7)
        self.play(FadeIn(a))
        self.play(FadeIn(b))
        cap = T("uneven lighting: the right side is 'all phase'", 22, RED).next_to(g, DOWN, buff=0.2).align_to(g, LEFT)
        self.play(FadeIn(cap))
        fixes = bullets(["uneven light: background subtraction, local thresholds",
                         "same brightness, different texture: add texture features",
                         "scratches, artefacts: better preparation, masks",
                         "always overlay the result on the image and look"], 24)
        fixes.next_to(cap, DOWN, buff=0.4).align_to(cap, LEFT)
        self.play(LaggedStart(*[FadeIn(x) for x in fixes], lag_ratio=0.3))
        self.next_slide(notes="Supervised CNN segmentation (U-Net, lecture 25) handles texture but needs labelled images.")


class L20_S5_Technique(Base):
    def construct(self):
        hd = header("Choose the technique for the question")
        self.play(FadeIn(hd))
        nl = Line(LEFT * 5, RIGHT * 5, color=GREY, stroke_width=4).shift(UP * 0.3)
        marks = VGroup()
        for i, s in enumerate(["1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm"]):
            p = nl.point_from_proportion(i / 6)
            marks.add(VGroup(Line(p + UP * 0.12, p + DOWN * 0.12, color=GREY), T(s, 18, GREY).next_to(p, DOWN, buff=0.18)))
        self.play(Create(nl), FadeIn(marks))
        spans = [("optical", 3.6, 6.0, BLUE, 0.5), ("SEM", 1.4, 5.0, ORANGE, 1.0), ("EBSD (orientation)", 2.4, 5.0, GREEN, 1.5)]
        for n, a, b, c, y in spans:
            r = Rectangle(width=(b - a) / 6 * 10, height=0.4, fill_color=c, fill_opacity=0.8, stroke_width=0)
            r.move_to([(a + b) / 2 / 6 * 10 - 5, 0.3 + y, 0])
            self.play(FadeIn(r), FadeIn(T(n, 20, "#FFFFFF", "BOLD").move_to(r)))
        x = T("XRD: bulk phase fractions, no map", 22, INK).move_to([0, -0.75, 0])
        self.play(FadeIn(x))
        q = table([["question", "technique"], ["ferrite grain size, 20 to 50 µm", "optical"],
                   ["pearlite lamellar spacing, 0.2 µm", "SEM"], ["texture of a rolled sheet", "EBSD"],
                   ["retained austenite fraction", "XRD"]], [5.6, 2.2], 0.5, 22)
        q.next_to(x, DOWN, buff=0.3)
        self.play(*[FadeIn(r[0]) for r in q], FadeIn(q[0][1]))
        self.ask("Pick a\ntechnique\nfor each.", -2.75, 2.8, 2.1, notes="Pairs, one minute. Resolution first, then the signal.")
        self.play(*[FadeIn(r[1]) for r in q[1:]])
        self.next_slide(notes="Course outcome 4: selecting a characterisation technique. Resolution first, then what "
                              "signal you need (orientation, composition, phase identity).")


class L20_S6_Wrap(Base):
    def construct(self):
        self.wrap(["k-means on pixel brightness segments phases",
                   "Report phase fractions over several fields, mean ± spread",
                   "Pick the imaging technique by length scale and signal"],
                  "phase fraction from a segmented grid; choose techniques",
                  "neural networks: neurons and layers")
