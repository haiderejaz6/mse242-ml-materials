"""MSE-242 Week 4 concept slides: linear regression."""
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
        self.title("Linear Regression:", "Fitting a Line Properly", 4)
        self.next_slide(notes="Our first model we fully understand. Running "
                              "example: bulk modulus K (stiffness) of 1,181 "
                              "compounds computed with DFT.")


# ---- 2. Least squares -------------------------------------------------------
class S02_LeastSquares(Base):
    def construct(self):
        hd = header("Which line is best?")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 10, 1], [0, 10, 1], "feature x", "property y", 6.2, 4.6)
        VGroup(ax, deco).move_to([-1.5, -0.8, 0])
        self.play(Create(ax), FadeIn(deco))
        rng = np.random.default_rng(1)
        xs = np.linspace(1, 9, 9)
        ys = 1.2 + 0.75 * xs + rng.normal(0, 0.8, xs.size)
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.08, color=BLUE)
                        for x, y in zip(xs, ys)])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.1))
        self.next_slide(notes="Ask: draw the best line in the air with your "
                              "finger. Everyone draws roughly the same line. "
                              "What rule did your eye use?")

        w = ValueTracker(0.1)
        xbar, ybar = xs.mean(), ys.mean()
        f = lambda x: ybar + w.get_value() * (x - xbar)
        line = always_redraw(lambda: ax.plot(f, x_range=[0, 10], color=ORANGE,
                                             stroke_width=5))
        res = always_redraw(lambda: VGroup(*[
            Line(ax.c2p(x, y), ax.c2p(x, f(x)), color=RED, stroke_width=3)
            for x, y in zip(xs, ys)]))
        sse = lambda: float(np.sum((ys - (ybar + w.get_value() * (xs - xbar))) ** 2))
        lab = always_redraw(lambda: VGroup(
            T("sum of squared", 24, INK), T("errors", 24, INK),
            T(f"{sse():.1f}", 40, RED, "BOLD")).arrange(DOWN, buff=0.15).move_to(
            [3.9, 0.6, 0]))
        self.play(Create(line), Create(res), FadeIn(lab))
        self.next_slide(notes="Red segments are residuals: actual minus "
                              "predicted. Square them (so signs do not cancel "
                              "and big misses count more), add them up.")
        best = float(np.polyfit(xs, ys, 1)[0])
        self.play(w.animate.set_value(1.4), run_time=2)
        self.play(w.animate.set_value(best), run_time=2)
        done = T("least squares: the line with the smallest total", 24, GREEN,
                 "BOLD").to_edge(DOWN, buff=0.3)
        self.play(FadeIn(done))
        self.next_slide(notes="For a straight line there is an exact formula; "
                              "scikit-learn's LinearRegression uses it. For "
                              "bigger models we need gradient descent: next "
                              "slide.")


# ---- 3. Gradient descent -----------------------------------------------------
class S03_Descent(Base):
    def construct(self):
        hd = header("Gradient descent: walk downhill")
        self.play(FadeIn(hd))
        ax, deco = axes([-1, 3, 1], [0, 10, 2], "slope w", "error", 6.4, 4.4)
        VGroup(ax, deco).move_to([-1.9, -0.8, 0])
        L = lambda w: 1.8 * (w - 1.0) ** 2 + 1.0
        curve = ax.plot(L, x_range=[-0.9, 2.9], color=BLUE, stroke_width=5)
        self.play(Create(ax), FadeIn(deco), Create(curve))
        side = lines(["error for every", "possible slope.", "",
                      "best slope = bottom", "of the bowl"], 24)
        side.move_to([3.4, 0.8, 0])
        self.play(FadeIn(side))
        self.next_slide(notes="Each point on this curve is one line from the "
                              "previous slide. We want the bottom, but a big "
                              "model has millions of weights: we cannot draw "
                              "the bowl, only feel the slope where we stand.")

        def walk(start, lr, n, col):
            ws = [start]
            for _ in range(n):
                ws.append(ws[-1] - lr * 3.6 * (ws[-1] - 1.0))
            ball = Dot(ax.c2p(ws[0], L(ws[0])), radius=0.13, color=col)
            self.play(FadeIn(ball))
            for a, b in zip(ws[:-1], ws[1:]):
                self.play(ball.animate.move_to(ax.c2p(b, L(b))), run_time=0.45)
            return ball

        self.play(FadeOut(side))
        rule = lines(["each step:", "w  <-  w - rate x slope", "",
                      "rate = learning rate"], 22)
        rule.move_to([3.4, 0.8, 0])
        self.play(FadeIn(rule))
        b1 = walk(-0.8, 0.12, 7, ORANGE)
        self.next_slide(notes="Each step: measure the slope of the bowl "
                              "(the gradient), step the opposite way. Steps "
                              "shrink automatically as the bowl flattens.")
        self.play(FadeOut(b1))
        bad = T("learning rate too big:", 24, RED, "BOLD").next_to(rule, DOWN, buff=0.4)
        bad.align_to(rule, LEFT)
        self.play(FadeIn(bad))
        b2 = walk(0.2, 0.6, 5, RED)
        self.next_slide(notes="Too large a rate overshoots and bounces, or "
                              "flies off. Too small crawls. Week 13 returns to "
                              "this for neural networks. In the notebook we "
                              "code this loop in 8 lines.")


# ---- 4. Many features --------------------------------------------------------
class S04_Multi(Base):
    def construct(self):
        hd = header("Many features: one weight each")
        self.play(FadeIn(hd))
        eq = lines(["K  =  w1 x (volume per atom)",
                    "    +  w2 x (mean melting point of the elements)",
                    "    +  w3 x (mean electronegativity)",
                    "    +  w4 x (mean valence electrons)  +  b"], 26)
        under(eq, hd, 0.5)
        self.play(FadeIn(eq))
        self.next_slide(notes="Same least-squares idea, now with 4 weights. In "
                              "matrix form: y = Xw + b; the linear algebra "
                              "review from week 3 pays off here.")
        cap = T("weights after standardising (GPa per standard deviation)", 22, GREY)
        vals = [("volume per atom", -25.7), ("melting point", 44.6),
                ("electronegativity", 11.9), ("valence electrons", 9.3)]
        base_x = 0.6
        bars = VGroup()
        for i, (n, v) in enumerate(vals):
            y = -0.7 - i * 0.65
            r = Rectangle(width=abs(v) * 0.07, height=0.42,
                          fill_color=GREEN if v > 0 else RED, fill_opacity=0.9,
                          stroke_width=0)
            r.move_to([base_x, y, 0], aligned_edge=LEFT if v > 0 else RIGHT)
            nm = T(n, 22).move_to([base_x - 2.1, y, 0], aligned_edge=RIGHT)
            vl = T(f"{v:+.1f}", 22, INK).move_to([base_x + 3.6, y, 0],
                                                 aligned_edge=LEFT)
            bars.add(VGroup(r, nm, vl))
        axis = Line([base_x, -0.35, 0], [base_x, -2.9, 0], color=GREY)
        cap.next_to(axis, UP, buff=0.1)
        self.play(FadeIn(cap), Create(axis))
        self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.3))
        self.next_slide(notes="These are the numbers the notebook produces "
                              "(random_state=0). Cold call: why is the volume "
                              "weight negative? (Bigger atoms, longer and "
                              "weaker bonds, softer solid.) Why melting point "
                              "positive? (Strong bonds resist both melting and "
                              "compression.) Weights compare fairly only "
                              "after standardising.")


# ---- 5. Metrics -------------------------------------------------------------
class S05_Metrics(Base):
    def construct(self):
        hd = header("How good is the model?")
        self.play(FadeIn(hd))
        m = VGroup(
            card("MAE: average size of the error", 9.2, 0.8, size=26),
            card("RMSE: like MAE, but big misses count more", 9.2, 0.8, size=26),
            card("R2: share of the variation explained (1 is perfect)", 9.2, 0.8,
                 size=26),
            card("Baseline: always predict the average. Beat it!", 9.2, 0.8,
                 stroke=ORANGE, size=26)).arrange(DOWN, buff=0.25)
        under(m, hd, 0.5)
        self.play(LaggedStart(*[FadeIn(x) for x in m], lag_ratio=0.3))
        self.next_slide(notes="MAE and RMSE are in the units of the property "
                              "(GPa here), which makes them easy to explain to "
                              "an engineer. R2 has no units. Always report a "
                              "baseline: in the notebook the mean-only model "
                              "is off by about 61 GPa on average.")
        self.clear_all()
        hd2 = header("Activity: MAE and RMSE by hand")
        rows = [("", "DFT K", "predicted", "error"),
                ("A", "100", "110", "+10"),
                ("B", "150", "140", "-10"),
                ("C", "200", "210", "+10"),
                ("D", "250", "220", "-30")]
        xs = [-4.4, -2.6, -0.6, 1.6]
        grid = VGroup()
        for i, r in enumerate(rows):
            y = 1.9 - i * 0.6
            grid.add(VGroup(*[T(c, 26, BLUE if i == 0 else INK,
                                "BOLD" if i == 0 else "NORMAL").move_to(
                [x, y, 0], aligned_edge=LEFT) for c, x in zip(r, xs) if c]))
        unit = T("all values in GPa", 22, GREY).next_to(grid, DOWN, buff=0.3)
        unit.align_to(grid, LEFT)
        qs = lines(["1. MAE = ?", "2. RMSE = ?",
                    "3. Which metric would an engineer who hates", "    rare big errors watch?"], 26, BLUE)
        qs.to_edge(DOWN, buff=0.5).to_edge(LEFT, buff=0.9)
        self.play(FadeIn(hd2), FadeIn(grid), FadeIn(unit), FadeIn(qs))
        self.next_slide(notes="MAE = (10+10+10+30)/4 = 15 GPa. RMSE = square "
                              "root of (100+100+100+900)/4 = square root of "
                              "300 = 17.3 GPa. RMSE is bigger because squaring "
                              "lets the single 30 GPa miss dominate. Answer 3: "
                              "RMSE. RMSE is never smaller than MAE.")
        ans = lines(["MAE = 15 GPa", "RMSE = 17.3 GPa",
                     "RMSE: the single 30 GPa miss dominates"], 28, GREEN)
        ans.move_to(qs, aligned_edge=LEFT)
        self.play(FadeOut(qs), FadeIn(ans))
        self.next_slide()
