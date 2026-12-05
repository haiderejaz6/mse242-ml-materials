"""MSE-242 Week 3 concept slides: turning a material into numbers."""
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
        self.title("Turning a Material", "into Numbers", 3)
        self.next_slide(notes="A model only understands numbers. Today: how a "
                              "chemical formula becomes a row of numbers, and "
                              "how to measure how similar two materials are.")


# ---- 2. Formula to feature vector ------------------------------------------
class S02_Formula(Base):
    def construct(self):
        hd = header("From a formula to a feature vector")
        self.play(FadeIn(hd))
        f = T("Fe2O3", 60, BLUE, "BOLD").move_to([0, 2.2, 0])
        self.play(Write(f))
        self.next_slide(notes="Ask: what does a model 'see' when we type "
                              "Fe2O3? Nothing yet: it is just text.")

        fr = VGroup(T("Fe  2 of 5 atoms  =  0.4", 28),
                    T("O    3 of 5 atoms  =  0.6", 28)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, 0.7, 0])
        s1 = T("step 1: atom fractions", 22, GREY).next_to(fr, UP, buff=0.15).align_to(fr, LEFT)
        self.play(FadeIn(fr), FadeIn(s1))
        self.next_slide()

        tab = VGroup(T("look up each element:", 22, GREY),
                     T("electronegativity:  Fe 1.83    O 3.44", 26),
                     T("atomic number:       Fe 26      O 8", 26)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.18).move_to([0, -0.8, 0])
        self.play(FadeIn(tab))
        self.next_slide(notes="Pauling electronegativities. The Magpie feature "
                              "set uses 22 element properties like these.")

        feats = VGroup(
            T("mean electronegativity  =  0.4 x 1.83 + 0.6 x 3.44  =  2.80", 24),
            T("range of electronegativity  =  3.44 - 1.83  =  1.61", 24),
            T("mean atomic number  =  0.4 x 26 + 0.6 x 8  =  15.2", 24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([0, -2.4, 0])
        self.play(LaggedStart(*[FadeIn(x) for x in feats], lag_ratio=0.5))
        self.next_slide()

        self.play(FadeOut(fr), FadeOut(s1), FadeOut(tab), FadeOut(feats))
        vec = T("Fe2O3   ->   [ 2.80,  1.61,  15.2,  ... ]", 36, INK)
        vec.move_to([0, 0.4, 0])
        note = lines(["22 element properties  x  6 statistics",
                      "(min, max, range, mean, deviation, mode)",
                      "=  132 numbers per formula  (Magpie features)"], 26, GREY)
        note.next_to(vec, DOWN, buff=0.7)
        self.play(Write(vec))
        self.play(FadeIn(note))
        self.next_slide(notes="Magpie: Ward et al. 2016. The weighted mean and "
                              "the range carry most of the information. Note "
                              "what is missing: structure. Fe2O3 hematite and "
                              "maghemite get identical vectors.")


# ---- 3. The feature matrix --------------------------------------------------
class S03_Matrix(Base):
    def construct(self):
        hd = header("Many materials: a matrix")
        self.play(FadeIn(hd))
        heads = ["", "mean EN", "range EN", "mean Z", "...", "gap (eV)"]
        rows = [["Fe2O3", "2.80", "1.61", "15.2", "...", "2.2"],
                ["NaCl", "2.05", "2.23", "14.0", "...", "8.5*"],
                ["GaP", "2.00", "0.38", "23.0", "...", "2.74"],
                ["...", "", "", "", "", "..."]]
        xs = [-4.6, -2.6, -0.9, 0.7, 2.1, 3.4]
        grid = VGroup()
        for i, r in enumerate([heads] + rows):
            y = 1.7 - i * 0.7
            grid.add(VGroup(*[T(c, 24, BLUE if i == 0 else INK,
                                "BOLD" if i == 0 else "NORMAL").move_to(
                [x, y, 0], aligned_edge=LEFT) for c, x in zip(r, xs) if c]))
        self.play(FadeIn(grid[0]))
        self.play(LaggedStart(*[FadeIn(g) for g in grid[1:]], lag_ratio=0.3))
        self.next_slide(notes="Each row: one material. Each column: one "
                              "feature. The last column is what we want to "
                              "predict. (*NaCl gap is not in our dataset; "
                              "8.5 eV is the textbook value. Check the GaP "
                              "numbers live in the notebook.)")

        bx = Rectangle(width=5.4, height=2.9, stroke_color=BLUE, stroke_width=4)
        bx.move_to([-0.25, 0.0, 0])
        by = Rectangle(width=1.4, height=2.9, stroke_color=ORANGE, stroke_width=4)
        by.move_to([3.85, 0.0, 0])
        lx = T("X : features", 28, BLUE, "BOLD").next_to(bx, DOWN, buff=0.4)
        ly = T("y : target", 28, ORANGE, "BOLD").next_to(by, DOWN, buff=0.4)
        self.play(Create(bx), Create(by), FadeIn(lx), FadeIn(ly))
        self.next_slide()
        shp = T("Our band gap data: X is 4,604 rows x 132 columns", 26, INK)
        shp.to_edge(DOWN, buff=0.5)
        self.play(Write(shp))
        self.next_slide(notes="Linear algebra review in one sentence: X is a "
                              "matrix, each row a vector in 132-dimensional "
                              "space. The model is a function from a row of X "
                              "to a value of y.")


# ---- 4. Distance and scaling -------------------------------------------------
class S04_Distance(Base):
    def construct(self):
        hd = header("Similar materials are close together")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 4, 1], [0, 4, 1], "feature 1", "feature 2", 5.0, 4.2)
        VGroup(ax, deco).move_to([-2.2, -0.8, 0])
        self.play(Create(ax), FadeIn(deco))
        pa, pb = ax.c2p(1, 1), ax.c2p(3.4, 2.8)
        da, db = Dot(pa, color=BLUE, radius=0.11), Dot(pb, color=ORANGE, radius=0.11)
        la = T("A", 26, BLUE, "BOLD").next_to(da, DOWN + LEFT, buff=0.08)
        lb = T("B", 26, ORANGE, "BOLD").next_to(db, UP + RIGHT, buff=0.08)
        self.play(FadeIn(da), FadeIn(db), FadeIn(la), FadeIn(lb))
        h = DashedLine(pa, ax.c2p(3.4, 1), color=GREY)
        v = DashedLine(ax.c2p(3.4, 1), pb, color=GREY)
        d = Line(pa, pb, color=RED, stroke_width=5)
        self.play(Create(h), Create(v))
        self.play(Create(d))
        eq = lines(["distance  =  square root of", "(d1)^2  +  (d2)^2", "",
                    "d1, d2: differences", "in each feature", "",
                    "same idea in", "132 dimensions"], 24)
        eq.move_to([3.1, 0.2, 0])
        self.play(FadeIn(eq))
        self.next_slide(notes="Pythagoras, extended to as many features as we "
                              "like: Euclidean distance. Small distance means "
                              "similar composition.")

        self.clear_all()
        hd2 = header("The trap: features in different units")
        self.play(FadeIn(hd2))
        r1 = T("mean electronegativity:  ranges about 0.8 to 4", 26)
        r2 = T("mean melting point:         ranges about 0 to 3800 K", 26)
        g = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        under(g, hd2, 0.6)
        self.play(FadeIn(g))
        self.next_slide(notes="Ask first: if two compounds differ by 1 in "
                              "electronegativity and 100 K in melting point, "
                              "which difference dominates the distance? (The "
                              "100 K one, by a factor of 10,000 once squared.)")
        bar1 = Rectangle(width=0.05, height=0.5, fill_color=BLUE, fill_opacity=1,
                         stroke_width=0)
        bar2 = Rectangle(width=5.8, height=0.5, fill_color=ORANGE, fill_opacity=1,
                         stroke_width=0)
        lb1 = T("difference 1 in EN", 22, BLUE)
        lb2 = T("difference 100 K", 22, ORANGE)
        b = VGroup(VGroup(lb1, bar1).arrange(RIGHT, buff=0.3),
                   VGroup(lb2, bar2).arrange(RIGHT, buff=0.3)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.3)
        b.next_to(g, DOWN, buff=0.7).align_to(g, LEFT)
        cap = T("contribution to the squared distance", 22, GREY).next_to(b, UP,
                                                                         buff=0.15)
        cap.align_to(b, LEFT)
        self.play(FadeIn(cap), GrowFromEdge(bar1, LEFT), FadeIn(lb1))
        self.play(GrowFromEdge(bar2, LEFT), FadeIn(lb2))
        self.next_slide()
        fix = VGroup(T("Fix: standardise every feature", 28, GREEN, "BOLD"),
                     T("z  =  (x  -  mean)  /  standard deviation", 28, INK),
                     T("now each feature has mean 0 and spread 1", 24, GREY)).arrange(
            DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(fix))
        self.next_slide(notes="In scikit-learn: StandardScaler. Statistics "
                              "review: mean and standard deviation. We fit the "
                              "scaler on training data only; that matters in "
                              "week 5.")


# ---- 5. Activity -----------------------------------------------------------
class S05_Nearest(Base):
    def construct(self):
        hd = header("Activity: who is the nearest neighbour?")
        self.play(FadeIn(hd))
        sub = T("Standardised features. Work it out on paper (2 minutes).", 24, GREY)
        under(sub, hd, 0.35)
        rows = [("", "feature 1", "feature 2", "gap (eV)"),
                ("Query Q", "0.0", "0.0", "?"),
                ("P", "1.0", "2.0", "1.1"),
                ("R", "2.0", "0.5", "3.4"),
                ("S", "-1.5", "1.5", "2.0")]
        xs = [-4.4, -1.8, 0.4, 2.6]
        grid = VGroup()
        for i, r in enumerate(rows):
            y = 1.4 - i * 0.7
            grid.add(VGroup(*[T(c, 26, BLUE if i == 0 else INK,
                                "BOLD" if i == 0 else "NORMAL").move_to(
                [x, y, 0], aligned_edge=LEFT) for c, x in zip(r, xs) if c]))
        self.play(FadeIn(sub), FadeIn(grid))
        qs = lines(["1. Which of P, R, S is closest to Q?",
                    "2. Predict Q's gap from its nearest neighbour."], 26, BLUE)
        qs.to_edge(DOWN, buff=0.6).align_to(sub, LEFT)
        self.play(FadeIn(qs))
        self.next_slide(notes="Squared distances: P 1+4 = 5, R 4+0.25 = 4.25, "
                              "S 2.25+2.25 = 4.5. Nearest is R (2.06), then S "
                              "(2.12), then P (2.24). Prediction: 3.4 eV. "
                              "Follow-up cold call: how close are R and S? "
                              "Would averaging the 2 nearest (2.7 eV) be "
                              "safer? This is k-nearest-neighbours.")
        ans = T("R is nearest (distance 2.06)  ->  predict 3.4 eV", 26, GREEN, "BOLD")
        ans.next_to(grid, DOWN, buff=0.35).align_to(sub, LEFT)
        self.play(FadeIn(ans))
        self.next_slide()
        self.clear_all()
        hd3 = header("Similar inputs, similar outputs")
        idea = lines(["Most ML models rest on one assumption:",
                      "materials with similar features",
                      "have similar properties.", "",
                      "When is that assumption wrong?"], 30)
        idea[-1].set_color(RED)
        under(idea, hd3, 0.8)
        self.play(FadeIn(hd3), FadeIn(idea))
        self.next_slide(notes="Answer to hold until the notebook: when the "
                              "features miss what matters, e.g. structure or "
                              "oxidation state. TiO2 vs Ti4O5 look alike to "
                              "Magpie, but one is an insulator and one a metal.")
