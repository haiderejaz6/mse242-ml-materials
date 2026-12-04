"""MSE-242 Week 1 concept slides: Why machine learning in materials engineering?

Render and convert (4:3, 1440x1080):
    manim-slides render w01_concepts.py S01_Title S02_SearchSpace S03_CostLadder \
        S04_WhatIsML S05_FourJobs S06_Pipeline
    manim-slides convert S01_Title S02_SearchSpace S03_CostLadder S04_WhatIsML \
        S05_FourJobs S06_Pipeline W01_concepts.html --one-file --offline

No LaTeX is needed: all text uses Pango (Text), not MathTex.
"""
import math

import numpy as np
from manim import (
    Arrow, Axes, Create, DashedLine, Dot, DOWN, FadeIn, FadeOut, GrowArrow,
    GrowFromEdge, LaggedStart, LEFT, Line, ORIGIN, Rectangle, RIGHT,
    RoundedRectangle, Text, Transform, UP, VGroup, Write, config,
)
from manim_slides import Slide

# ---- 4:3 frame -------------------------------------------------------------
config.pixel_width = 1440
config.pixel_height = 1080
config.frame_height = 8.0
config.frame_width = 8.0 * 4 / 3
config.background_color = "#FFFFFF"

BLUE = "#0B3D91"     # NUST blue, matches the CHE-226 RISE theme
ORANGE = "#D9822B"
GREEN = "#2E7D32"
RED = "#C62828"
INK = "#1A1A1A"
GREY = "#6B6B6B"
LIGHT = "#E8EEF8"
FONT = "Inter"


def T(s, size=32, color=INK, weight="NORMAL"):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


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


class Base(Slide):
    def clear_all(self):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)


# ---- 1. Title --------------------------------------------------------------
class S01_Title(Base):
    def construct(self):
        band = Rectangle(width=config.frame_width, height=3.2, fill_color=BLUE,
                         fill_opacity=1, stroke_width=0)
        t1 = T("Why Machine Learning", 54, "#FFFFFF", "BOLD")
        t2 = T("in Materials Engineering?", 54, "#FFFFFF", "BOLD")
        title = VGroup(t1, t2).arrange(DOWN, buff=0.2).move_to(band)
        sub = T("MSE-242  |  Week 1", 30, GREY).next_to(band, DOWN, buff=0.6)
        self.play(FadeIn(band), Write(title), run_time=1.5)
        self.play(FadeIn(sub))
        self.next_slide(notes="Welcome. Today: why ML matters for materials, "
                              "what it actually is, and the map of the course.")


# ---- 2. The search space ---------------------------------------------------
class S02_SearchSpace(Base):
    def construct(self):
        hd = header("How many materials could we make?")
        self.play(FadeIn(hd))
        premise = T("Take about 80 usable elements and mix them.", 30)
        premise.next_to(hd, DOWN, buff=0.5).align_to(hd, LEFT)
        self.play(Write(premise))
        self.next_slide(notes="Ask first: how many binary combinations? "
                              "Let them guess before the bars appear.")

        data = [("2 elements", 3160, "3,160"),
                ("3 elements", 82160, "82,160"),
                ("4 elements", 1581580, "1,581,580")]
        base_y = -2.4
        unit = 0.5  # height per decade (log10 scale)
        bars, labels, values = VGroup(), VGroup(), VGroup()
        for i, (name, n, txt) in enumerate(data):
            h = unit * math.log10(n)
            x = -3.0 + i * 3.0
            bar = Rectangle(width=1.6, height=h, fill_color=[BLUE, ORANGE, RED][i],
                            fill_opacity=0.9, stroke_width=0)
            bar.move_to([x, base_y + h / 2, 0])
            bars.add(bar)
            labels.add(T(name, 26).next_to(bar, DOWN, buff=0.2))
            values.add(T(txt, 28, INK, "BOLD").next_to(bar, UP, buff=0.15))
        axis = Line([-4.4, base_y, 0], [4.4, base_y, 0], color=GREY)
        note = T("heights on a log scale", 20, GREY)
        note.next_to(premise, DOWN, buff=0.2).align_to(premise, LEFT)
        self.play(Create(axis), FadeIn(labels), FadeIn(note))
        for b, v in zip(bars, values):
            self.play(GrowFromEdge(b, DOWN), FadeIn(v), run_time=0.9)
            self.next_slide()

        caveat = T("...before choosing ratios, structures or processing.", 26, GREY)
        caveat.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(caveat))
        self.next_slide(notes="Counts are element combinations only (80 choose k). "
                              "Each combination has many stoichiometries and "
                              "polymorphs, so the real space is far larger.")

        self.clear_all()
        hd2 = header("Cold call")
        q = VGroup(
            T("One DFT calculation: about 1 day on one node.", 30),
            T("How long to compute every 4-element", 30),
            T("combination just once?", 30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        q.next_to(hd2, DOWN, buff=0.8).align_to(hd2, LEFT)
        self.play(FadeIn(hd2), Write(q))
        self.next_slide(notes="Answer: 1,581,580 days, about 4,300 years. "
                              "Then ask: so how do we choose which ones to compute?")
        ans = T("1,581,580 days  =  about 4,300 years", 36, RED, "BOLD")
        ans.next_to(q, DOWN, buff=0.9).align_to(q, LEFT)
        self.play(Write(ans))
        self.next_slide()


# ---- 3. Cost ladder --------------------------------------------------------
class S03_CostLadder(Base):
    def construct(self):
        hd = header("Time to get one property value")
        self.play(FadeIn(hd))
        # log10(seconds): 1 ms = -3 ... 1 month ~ 6.4
        x0, x1 = -4.6, 4.6
        lo, hi = -3.0, 7.0

        def X(log_s):
            return x0 + (log_s - lo) / (hi - lo) * (x1 - x0)

        y_axis = -2.6
        axis = Line([X(lo), y_axis, 0], [X(hi), y_axis, 0], color=GREY)
        ticks = VGroup()
        for name, s in [("1 ms", 1e-3), ("1 s", 1), ("1 min", 60),
                        ("1 h", 3600), ("1 day", 86400), ("1 month", 2.6e6)]:
            x = X(math.log10(s))
            ticks.add(Line([x, y_axis - 0.1, 0], [x, y_axis + 0.1, 0], color=GREY))
            ticks.add(T(name, 20, GREY).move_to([x, y_axis - 0.4, 0]))
        self.play(Create(axis), FadeIn(ticks))

        rows = [("Experiment", "synthesise and measure: weeks", 1.2e6, GREEN, 1.3),
                ("DFT", "one compound: hours to days", 8.6e4, BLUE, 0.0),
                ("ML model", "one compound: milliseconds", 2e-3, ORANGE, -1.3)]
        for name, desc, s, col, y in rows:
            bar = Rectangle(width=max(X(math.log10(s)) - x0, 0.12), height=0.55,
                            fill_color=col, fill_opacity=0.85, stroke_width=0)
            bar.move_to([x0, y, 0], aligned_edge=LEFT)
            lab = T(name, 26, col, "BOLD")
            d = T(desc, 22, INK)
            row = VGroup(lab, d).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
            row.next_to(bar, UP, buff=0.1).align_to(bar, LEFT)
            self.play(FadeIn(row), GrowFromEdge(bar, LEFT), run_time=1.0)
            self.next_slide()

        msg = T("ML = a fast stand-in, trained on slow, trusted data", 28, BLUE, "BOLD")
        msg.to_edge(DOWN, buff=0.25)
        self.play(Write(msg))
        self.next_slide(notes="Key point: ML does not replace DFT or experiment. "
                              "It learns from them, then screens millions of "
                              "candidates so the expensive methods are spent wisely. "
                              "Speed is free; accuracy is inherited from the data.")


# ---- 4. What is ML? --------------------------------------------------------
class S04_WhatIsML(Base):
    def construct(self):
        hd = header("What does a model actually learn?")
        self.play(FadeIn(hd))
        ax = Axes(x_range=[0, 3.2, 0.5], y_range=[0, 8, 1], x_length=7.4,
                  y_length=4.6, tips=False,
                  axis_config={"color": GREY, "include_ticks": False})
        ax.move_to([0.4, -0.7, 0])
        xl = T("feature: electronegativity difference", 22, GREY)
        xl.next_to(ax, DOWN, buff=0.2)
        yl = T("property: band gap", 22, GREY).rotate(math.pi / 2)
        yl.next_to(ax, LEFT, buff=0.2)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))

        rng = np.random.default_rng(3)
        xs = np.sort(rng.uniform(0.2, 2.4, 22))
        f = lambda x: 0.35 + 1.0 * x + 0.45 * x ** 2
        ys = f(xs) + rng.normal(0, 0.45, xs.size)
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.07, color=BLUE)
                        for x, y in zip(xs, ys)])
        tag = T("training data: known examples", 24, BLUE).move_to([-1.6, 2.0, 0])
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.08),
                  FadeIn(tag))
        self.next_slide(notes="Each dot is a compound we already measured or computed.")

        c = np.polyfit(xs, ys, 2)
        g = lambda x: np.polyval(c, x)
        curve = ax.plot(g, x_range=[0.2, 2.4], color=ORANGE, stroke_width=5)
        tag2 = T("model: a learned function y = f(x)", 24, ORANGE)
        tag2.move_to(tag)
        self.play(Create(curve), Transform(tag, tag2), run_time=1.5)
        self.next_slide()

        xq = 1.6
        p_axis = ax.c2p(xq, 0)
        p_curve = ax.c2p(xq, g(xq))
        p_y = ax.c2p(0, g(xq))
        v = DashedLine(p_axis, p_curve, color=GREEN)
        hline = DashedLine(p_curve, p_y, color=GREEN)
        star = Dot(p_curve, radius=0.12, color=GREEN)
        tag3 = T("new compound: predict instantly", 24, GREEN).move_to(tag)
        self.play(Create(v), FadeIn(star), Transform(tag, tag3))
        self.play(Create(hline))
        self.next_slide()

        xf = 3.05
        far = Dot(ax.c2p(xf, 0), radius=0.1, color=RED)
        qm = T("?", 48, RED, "BOLD").next_to(ax.c2p(xf, 4.5), UP, buff=0)
        tag4 = T("far from the data: the model is guessing", 24, RED).move_to(tag)
        self.play(FadeIn(far), FadeIn(qm), Transform(tag, tag4))
        self.next_slide(notes="Extrapolation. Ask: would you trust this prediction? "
                              "Why not? (no training examples nearby). This idea "
                              "returns in weeks 5 and 8.")


# ---- 5. Four jobs ----------------------------------------------------------
class S05_FourJobs(Base):
    def construct(self):
        hd = header("Forward and inverse")
        self.play(FadeIn(hd))
        left = card("Composition\nStructure\nProcessing", w=2.7, h=2.2, size=26)
        right = card("Properties\n(gap, strength,\nstability...)", w=2.7, h=2.2,
                     size=26)
        left.move_to([-3.55, 0.6, 0])
        right.move_to([3.55, 0.6, 0])
        self.play(FadeIn(left), FadeIn(right))
        fwd = Arrow(left.get_right() + UP * 0.45, right.get_left() + UP * 0.45,
                    color=BLUE, stroke_width=6, buff=0.1)
        fl = T("prediction (forward)", 24, BLUE).next_to(fwd, UP, buff=0.1)
        self.play(GrowArrow(fwd), FadeIn(fl))
        self.next_slide(notes="Forward: given the material, what are its properties? "
                              "Most of this course lives here.")
        inv = Arrow(right.get_left() + DOWN * 0.45, left.get_right() + DOWN * 0.45,
                    color=ORANGE, stroke_width=6, buff=0.1)
        il = T("design (inverse)", 24, ORANGE).next_to(inv, DOWN, buff=0.1)
        self.play(GrowArrow(inv), FadeIn(il))
        self.next_slide(notes="Inverse: given the properties we want, which material? "
                              "Much harder. Week 16.")

        jobs = VGroup(
            card("1  Property prediction", 4.6, 0.75, size=24),
            card("2  Discovery by screening", 4.6, 0.75, size=24),
            card("3  Structure-property insight", 4.6, 0.75, size=24),
            card("4  Inverse design", 4.6, 0.75, size=24),
        ).arrange_in_grid(rows=2, cols=2, buff=(0.4, 0.25))
        jobs.to_edge(DOWN, buff=0.35)
        self.play(LaggedStart(*[FadeIn(j) for j in jobs], lag_ratio=0.25))
        self.next_slide()

        self.clear_all()
        hd2 = header("Think, pair, share: which job is it?")
        lines = [("A.", "Estimate the yield strength of a new steel", "from its composition."),
                 ("B.", "Rank 10,000 oxides to find water-splitting", "photocatalysts worth testing."),
                 ("C.", "Find which elements make a metallic glass", "form easily, and why."),
                 ("D.", "Ask for an alloy with density below 5 g/cm3", "and strength above 1 GPa.")]
        sc = VGroup()
        for k, a, b in lines:
            lab = T(k, 26, BLUE, "BOLD")
            body = VGroup(T(a, 26), T(b, 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            sc.add(VGroup(lab, body).arrange(RIGHT, aligned_edge=UP, buff=0.25))
        sc.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        sc.next_to(hd2, DOWN, buff=0.5).align_to(hd2, LEFT)
        key = VGroup(*[T(s, 20, GREY) for s in
                       ["1 prediction", "2 discovery", "3 insight", "4 design"]])
        key.arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(hd2), FadeIn(sc), FadeIn(key))
        self.next_slide(notes="Answers: A-1 prediction, B-2 discovery, C-3 insight, "
                              "D-4 inverse design. Push on C: a model can predict "
                              "well without explaining why; insight needs "
                              "interpretable features or feature importance (week 7).")


# ---- 6. Pipeline / course map ---------------------------------------------
class S06_Pipeline(Base):
    def construct(self):
        hd = header("The materials informatics pipeline")
        self.play(FadeIn(hd))
        steps = [("Data", "wk 2"), ("Features", "wk 3"), ("Model", "wk 4-14"),
                 ("Validate", "wk 5, 8"), ("Use", "wk 15-16")]
        cols = [GREEN, BLUE, ORANGE, RED, BLUE]
        boxes = VGroup()
        for (name, wk), col in zip(steps, cols):
            b = card(name, w=1.75, h=1.0, stroke=col, size=24)
            w = T(wk, 20, GREY).next_to(b, DOWN, buff=0.15)
            boxes.add(VGroup(b, w))
        boxes.arrange(RIGHT, buff=0.32).move_to([0, 1.0, 0])
        arrows = VGroup(*[
            Arrow(boxes[i][0].get_right(), boxes[i + 1][0].get_left(),
                  buff=0.04, color=GREY, stroke_width=4,
                  max_tip_length_to_length_ratio=0.5)
            for i in range(len(boxes) - 1)])
        for i, b in enumerate(boxes):
            anims = [FadeIn(b)]
            if i > 0:
                anims.insert(0, GrowArrow(arrows[i - 1]))
            self.play(*anims, run_time=0.7)
        self.next_slide(notes="This is the course map. Every week slots into one box. "
                              "Validation sits early on purpose: we judge every "
                              "model honestly from week 5.")

        ex = VGroup(
            T("Data: Materials Project, experiments", 24),
            T("Features: formula to numbers", 24),
            T("Model: regression, trees, clustering, neural nets", 24),
            T("Validate: test on compounds the model never saw", 24),
            T("Use: screen, explain, design, ML potentials", 24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        ex.next_to(boxes, DOWN, buff=0.6).align_to(hd, LEFT).shift(RIGHT * 0.2)
        self.play(LaggedStart(*[FadeIn(e) for e in ex], lag_ratio=0.2))
        self.next_slide()

        nxt = T("Next: can a model guess band gaps better than you?", 28, BLUE, "BOLD")
        nxt.to_edge(DOWN, buff=0.3)
        self.play(Write(nxt))
        self.next_slide(notes="Switch to the notebook now.")
