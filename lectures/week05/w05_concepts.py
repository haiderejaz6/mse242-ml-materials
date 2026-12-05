"""MSE-242 Week 5 concept slides: overfitting, cross-validation, regularisation."""
import math

import numpy as np
from manim import (
    Arrow, Axes, Create, DashedLine, DecimalNumber, Dot, DOWN, FadeIn, FadeOut,
    GrowArrow, GrowFromEdge, LaggedStart, LEFT, Line, ORIGIN, Rectangle, RIGHT,
    ReplacementTransform, RoundedRectangle, Square, Text, Transform, UP, VGroup,
    ValueTracker, Write, always_redraw, config,
)
from manim_slides import Slide

# ---- 4:3 frame (same style as week 1) --------------------------------------
config.pixel_width = 1440
config.pixel_height = 1080
config.frame_height = 8.0
config.frame_width = 8.0 * 4 / 3
config.background_color = "#FFFFFF"

BLUE = "#0B3D91"     # NUST blue, matches the RISE theme
ORANGE = "#D9822B"
GREEN = "#2E7D32"
RED = "#C62828"
INK = "#1A1A1A"
GREY = "#6B6B6B"
LIGHT = "#E8EEF8"
FONT = "Inter"


def T(s, size=32, color=INK, weight="NORMAL"):
    t = Text(s, font=FONT, font_size=size, color=color, weight=weight)
    if t.width > config.frame_width - 1.2:   # never run off the 4:3 frame
        t.scale_to_fit_width(config.frame_width - 1.2)
    return t


def header(s):
    h = T(s, 36, BLUE, "BOLD").to_edge(UP, buff=0.5).to_edge(LEFT, buff=0.6)
    rule = Line(LEFT, RIGHT, color=BLUE, stroke_width=4)
    rule.set_width(config.frame_width - 1.2).next_to(h, DOWN, buff=0.15)
    rule.align_to(h, LEFT)
    return VGroup(h, rule)


def card(text, w=4.6, h=1.0, fill=LIGHT, stroke=BLUE, size=26, color=INK):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.15,
                           stroke_color=stroke, stroke_width=3,
                           fill_color=fill, fill_opacity=1)
    label = T(text, size, color)
    if label.width > w - 0.3:
        label.scale_to_fit_width(w - 0.3)
    return VGroup(box, label.move_to(box))


def lines(strs, size=26, color=INK, buff=0.18):
    """Left-aligned stack of text lines; "" makes a blank spacer line."""
    items = [T(s, size, color) if s else
             Rectangle(width=0.1, height=size / 80, stroke_width=0, fill_opacity=0)
             for s in strs]
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def under(mob, hd, buff=0.5):
    return mob.next_to(hd, DOWN, buff=buff).align_to(hd, LEFT)


class Base(Slide):
    max_duration_before_split_reverse = None  # avoids a multiprocessing hang

    def clear_all(self):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)

    def title(self, l1, l2, week):
        band = Rectangle(width=config.frame_width, height=3.2, fill_color=BLUE,
                         fill_opacity=1, stroke_width=0)
        t = VGroup(T(l1, 50, "#FFFFFF", "BOLD"), T(l2, 50, "#FFFFFF", "BOLD"))
        t.arrange(DOWN, buff=0.2).move_to(band)
        if t.width > config.frame_width - 1:
            t.scale_to_fit_width(config.frame_width - 1)
        sub = T(f"MSE-242  |  Week {week}", 30, GREY).next_to(band, DOWN, buff=0.6)
        self.play(FadeIn(band), Write(t), run_time=1.5)
        self.play(FadeIn(sub))


def axes(xr, yr, xl, yl, xlen=6.0, ylen=4.5, xnum=None, ynum=None, size=20):
    """Axes with Text tick labels (no LaTeX needed)."""
    ax = Axes(x_range=xr, y_range=yr, x_length=xlen, y_length=ylen, tips=False,
              axis_config={"color": GREY})
    labels = VGroup()
    for v in (xnum or []):
        labels.add(T(f"{v:g}", size, GREY).next_to(ax.c2p(v, yr[0]), DOWN, buff=0.12))
    for v in (ynum or []):
        labels.add(T(f"{v:g}", size, GREY).next_to(ax.c2p(xr[0], v), LEFT, buff=0.12))
    xlab = T(xl, size + 2, GREY).next_to(ax, DOWN, buff=0.45 if xnum else 0.15)
    ylab = T(yl, size + 2, GREY).rotate(math.pi / 2)
    ylab.next_to(ax, LEFT, buff=0.55 if ynum else 0.15)
    return ax, VGroup(labels, xlab, ylab)


# ---- 1. Title --------------------------------------------------------------
class S01_Title(Base):
    def construct(self):
        self.title("Overfitting and", "Honest Testing", 5)
        self.next_slide(notes="Today's question: how do we know a model will "
                              "work on materials it has never seen? This is "
                              "the most important idea of the course.")


def poly_fit(xs, ys, deg):
    c = np.polynomial.polynomial.Polynomial.fit(xs, ys, deg)
    return lambda x: float(c(x))


# ---- 2. Overfitting -----------------------------------------------------------
class S02_Overfit(Base):
    def construct(self):
        hd = header("More flexible is not always better")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 1, 0.25], [0, 3, 1], "composition x", "property",
                        6.0, 4.6)
        VGroup(ax, deco).move_to([-1.9, -0.8, 0])
        self.play(Create(ax), FadeIn(deco))
        rng = np.random.default_rng(227)
        true = lambda x: 0.5 + 4 * x - 3.5 * x ** 2
        xs = np.sort(rng.uniform(0.04, 0.96, 9))
        ys = true(xs) + rng.normal(0, 0.12, xs.size)
        xt = np.linspace(xs.min() + 0.03, xs.max() - 0.03, 6)
        yt = true(xt) + rng.normal(0, 0.12, xt.size)
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.08, color=BLUE)
                        for x, y in zip(xs, ys)])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.08))
        prev = None
        fits = {}
        for deg, col, name in [(1, GREY, "degree 1"), (2, GREEN, "degree 2"),
                               (7, RED, "degree 7")]:
            f = poly_fit(xs, ys, deg)
            fits[deg] = f
            curve = ax.plot(f, x_range=[xs.min(), xs.max(), 0.002],
                            color=col, stroke_width=5)
            tr = float(np.mean(np.abs([f(x) - y for x, y in zip(xs, ys)])))
            lab = VGroup(T(name, 26, col, "BOLD"),
                         T("training error", 22), T(f"{tr:.3f}", 22)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.08)
            lab.move_to([2.7, 1.6, 0], aligned_edge=LEFT)
            anims = [Create(curve), FadeIn(lab)]
            if prev:
                anims += [FadeOut(prev[0]), FadeOut(prev[1])]
            self.play(*anims, run_time=1.5)
            prev = (curve, lab)
            self.next_slide(notes={1: "A straight line misses the curve: "
                                      "underfitting.",
                                   2: "Degree 2 follows the trend.",
                                   7: "Degree 7 with 9 points passes almost "
                                      "through every point. Training error "
                                      "near zero. Ask: is this the best "
                                      "model?"}[deg])
        tdots = VGroup(*[Dot(ax.c2p(x, y), radius=0.1, color=ORANGE)
                         for x, y in zip(xt, yt)])
        te7 = float(np.mean(np.abs([fits[7](x) - y for x, y in zip(xt, yt)])))
        te2 = float(np.mean(np.abs([fits[2](x) - y for x, y in zip(xt, yt)])))
        tl = lines(["new data (orange)", "error on it:", f"degree 7:  {te7:.2f}",
                    f"degree 2:  {te2:.2f}"], 22, INK)
        tl[0].set_color(ORANGE)
        tl.next_to(prev[1], DOWN, buff=0.4).align_to(prev[1], LEFT)
        self.play(LaggedStart(*[FadeIn(d) for d in tdots], lag_ratio=0.1),
                  FadeIn(tl))
        self.next_slide(notes="Orange points are new measurements the model "
                              "never saw. The wiggly model memorised the noise "
                              "in the blue points: overfitting. The real test "
                              "is always new data.")


# ---- 3. U curve ----------------------------------------------------------------
class S03_UCurve(Base):
    def construct(self):
        hd = header("The sweet spot")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 10, 1], [0, 6, 1], "model flexibility", "error",
                        7.6, 4.6)
        VGroup(ax, deco).move_to([0, -0.6, 0])
        self.play(Create(ax), FadeIn(deco))
        trc = ax.plot(lambda x: 4.8 * np.exp(-0.35 * x) + 0.2, x_range=[0.3, 9.8],
                      color=BLUE, stroke_width=5)
        tec = ax.plot(lambda x: 4.8 * np.exp(-0.35 * x) + 0.2 + 0.045 * x ** 2,
                      x_range=[0.3, 9.8], color=ORANGE, stroke_width=5)
        l1 = T("training error", 24, BLUE).next_to(ax.c2p(9.8, 0.4), UP, buff=0.1)
        l1.shift(LEFT * 1.0)
        l2 = T("error on new data", 24, ORANGE).next_to(ax.c2p(9.6, 4.6), LEFT,
                                                       buff=0.1)
        self.play(Create(trc), FadeIn(l1))
        self.next_slide(notes="Training error always goes down as the model "
                              "gets more flexible. It can reach zero.")
        self.play(Create(tec), FadeIn(l2))
        self.next_slide()
        xm = 4.9
        v = DashedLine(ax.c2p(xm, 0), ax.c2p(xm, 5.6), color=GREEN)
        z1 = T("underfit", 24, GREY).move_to(ax.c2p(2.0, 5.5))
        z2 = T("sweet spot", 24, GREEN, "BOLD").next_to(v, UP, buff=0.05)
        z3 = T("overfit", 24, RED).move_to(ax.c2p(8.4, 5.5))
        self.play(Create(v), FadeIn(z1), FadeIn(z2), FadeIn(z3))
        self.next_slide(notes="We can only see the orange curve if we hold "
                              "data back. That is what cross-validation does.")


# ---- 4. Cross-validation ---------------------------------------------------------
class S04_KFold(Base):
    def construct(self):
        hd = header("5-fold cross-validation")
        self.play(FadeIn(hd))
        sub = T("Split the data into 5 parts. Each part is the test set once.",
                24, GREY)
        under(sub, hd, 0.35)
        self.play(FadeIn(sub))
        rounds = VGroup()
        scores = [0.81, 0.77, 0.79, 0.74, 0.80]
        for r in range(5):
            row = VGroup()
            for k in range(5):
                test = k == r
                b = Rectangle(width=1.0, height=0.55,
                              fill_color=ORANGE if test else LIGHT,
                              fill_opacity=1, stroke_color=BLUE, stroke_width=2)
                row.add(b)
            row.arrange(RIGHT, buff=0.08)
            lab = T(f"round {r + 1}", 22, GREY).next_to(row, LEFT, buff=0.3)
            sc = T(f"test MAE {scores[r]:.2f}", 22, INK).next_to(row, RIGHT, buff=0.3)
            rounds.add(VGroup(lab, row, sc))
        rounds.arrange(DOWN, buff=0.25).move_to([0, -0.4, 0])
        key = VGroup(Rectangle(width=0.4, height=0.3, fill_color=LIGHT,
                               fill_opacity=1, stroke_color=BLUE),
                     T("train", 22), Rectangle(width=0.4, height=0.3,
                                               fill_color=ORANGE, fill_opacity=1,
                                               stroke_color=BLUE),
                     T("test", 22)).arrange(RIGHT, buff=0.2)
        key.next_to(rounds, UP, buff=0.3)
        self.play(FadeIn(key))
        for r in rounds:
            self.play(FadeIn(r), run_time=0.6)
        self.next_slide(notes="Every compound is tested exactly once, by a "
                              "model that never saw it. Numbers are "
                              "illustrative.")
        avg = T("CV score = average = 0.78  (spread 0.74 to 0.81)", 28, GREEN, "BOLD")
        avg.to_edge(DOWN, buff=0.4)
        self.play(Write(avg))
        self.next_slide(notes="The spread tells you how much to trust the "
                              "number. Use CV to choose settings (degree, "
                              "alpha, k). Keep a final test set locked away "
                              "for the very end, otherwise you tune to it.")


# ---- 5. Regularisation -----------------------------------------------------------
class S05_Regularise(Base):
    def construct(self):
        hd = header("Regularisation: a price on big weights")
        self.play(FadeIn(hd))
        eq = T("minimise:   error  +  alpha  x  size of the weights", 28)
        under(eq, hd, 0.45)
        self.play(FadeIn(eq))
        w0 = np.array([1.6, -1.2, 0.9, 0.5, -0.35, 0.2, -0.12, 0.08])
        a = ValueTracker(0.0)
        base_y = -1.0

        def bars(kind, x0):
            def make():
                al = a.get_value()
                if kind == "ridge":
                    w = w0 / (1 + al)
                else:
                    w = np.sign(w0) * np.maximum(np.abs(w0) - 0.35 * al, 0)
                g = VGroup()
                for i, v in enumerate(w):
                    h = abs(v) * 1.3
                    r = Rectangle(width=0.32, height=max(h, 0.001),
                                  fill_color=GREEN if v >= 0 else RED,
                                  fill_opacity=0.9 if h > 0.001 else 0,
                                  stroke_width=0)
                    r.move_to([x0 + i * 0.42, base_y, 0],
                              aligned_edge=DOWN if v >= 0 else UP)
                    g.add(r)
                return g
            return always_redraw(make)

        lr = T("ridge", 28, BLUE, "BOLD").move_to([-3.0, 1.2, 0])
        ll = T("lasso", 28, BLUE, "BOLD").move_to([2.6, 1.2, 0])
        ax1 = Line([-4.6, base_y, 0], [-1.3, base_y, 0], color=GREY)
        ax2 = Line([1.0, base_y, 0], [4.3, base_y, 0], color=GREY)
        b1, b2 = bars("ridge", -4.4), bars("lasso", 1.2)
        al = always_redraw(lambda: T(f"alpha = {a.get_value():.1f}", 28, ORANGE,
                                     "BOLD").to_edge(DOWN, buff=0.5))
        self.play(FadeIn(lr), FadeIn(ll), Create(ax1), Create(ax2), FadeIn(b1),
                  FadeIn(b2), FadeIn(al))
        self.next_slide(notes="Eight weights of a linear model. Alpha is the "
                              "price; alpha = 0 is plain least squares.")
        self.play(a.animate.set_value(1.5), run_time=3)
        self.next_slide(notes="Ridge shrinks every weight smoothly but none "
                              "reach zero. Lasso pushes small weights to "
                              "exactly zero: it chooses features for you.")
        self.play(a.animate.set_value(3.0), run_time=2)
        note = T("lasso keeps only the features that earn their place", 24, GREEN)
        note.next_to(al, UP, buff=0.3)
        self.play(FadeIn(note))
        self.next_slide(notes="In the notebook, lasso with alpha 0.01 keeps "
                              "about 51 of 132 Magpie features and cuts the "
                              "cross-validated error of the plain linear model "
                              "from about 0.95 to 0.78 eV.")


# ---- 6. Activity -------------------------------------------------------------------
class S06_Choose(Base):
    def construct(self):
        hd = header("Activity: which model would you use?")
        self.play(FadeIn(hd))
        sub = T("Band gap models, 132 Magpie features. Errors in eV (MAE).", 24, GREY)
        under(sub, hd, 0.35)
        rows = [("model", "training", "5-fold CV"),
                ("A  linear regression", "0.75", "0.95"),
                ("B  1-nearest neighbour", "0.00", "0.49"),
                ("C  lasso, alpha 0.01", "0.77", "0.78"),
                ("D  15-nearest neighbours", "0.54", "0.58")]
        xs = [-4.6, 0.4, 2.8]
        grid = VGroup()
        for i, r in enumerate(rows):
            y = 1.3 - i * 0.62
            grid.add(VGroup(*[T(c, 26, BLUE if i == 0 else INK,
                                "BOLD" if i == 0 else "NORMAL").move_to(
                [x, y, 0], aligned_edge=LEFT) for c, x in zip(r, xs)]))
        qs = lines(["1. Which models are overfitting? How can you tell?",
                    "2. Which would you use to screen new compounds?"], 26, BLUE)
        qs.to_edge(DOWN, buff=0.7).align_to(sub, LEFT)
        self.play(FadeIn(sub), FadeIn(grid), FadeIn(qs))
        self.next_slide(notes="Real numbers from this week's notebook. "
                              "1: A and B, the gap between training and CV "
                              "error (B memorises: training error 0). C has "
                              "almost no gap. 2: B has the lowest CV error, so "
                              "by the honest measure it is best, even though it "
                              "overfits. The gap is a warning, the CV number "
                              "is the decision. D is a safer runner-up. Push: "
                              "would you trust B for a compound unlike any in "
                              "the data? (No: nearest neighbours cannot "
                              "extrapolate, week 1 slide 4.)")
