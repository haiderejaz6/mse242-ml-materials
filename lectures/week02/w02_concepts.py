"""MSE-242 Week 2 concept slides: where materials data comes from."""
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
    return VGroup(*[T(s, size, color) for s in strs]).arrange(
        DOWN, aligned_edge=LEFT, buff=buff)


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
        self.title("Where Does Materials", "Data Come From?", 2)
        self.next_slide(notes="Last week: ML learns from data. Today: where "
                              "that data comes from, and why you should never "
                              "trust a number without knowing how it was made.")


# ---- 2. Three sources ------------------------------------------------------
class S02_Sources(Base):
    def construct(self):
        hd = header("Two ways to get a property value")
        self.play(FadeIn(hd))
        exp = card("Experiment\nsynthesise + measure", w=4.2, h=1.4, stroke=GREEN,
                   size=26)
        dft = card("DFT calculation\nsolve for electrons", w=4.2, h=1.4,
                   stroke=BLUE, size=26)
        VGroup(exp, dft).arrange(RIGHT, buff=1.2).move_to([0, 1.6, 0])
        self.play(FadeIn(exp), FadeIn(dft))
        self.next_slide(notes="Ask: who here has measured a property in a lab? "
                              "Both routes end as numbers in a table.")

        db = card("Database: one row per compound", w=7.5, h=0.9, size=26,
                  fill="#FFFFFF")
        db.move_to([0, -0.4, 0])
        a1 = Arrow(exp.get_bottom(), db.get_top() + LEFT * 2, color=GREEN,
                   stroke_width=5, buff=0.1)
        a2 = Arrow(dft.get_bottom(), db.get_top() + RIGHT * 2, color=BLUE,
                   stroke_width=5, buff=0.1)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(db))
        self.next_slide()

        r1 = T("Si   band gap  1.12 eV   (experiment, room temperature)", 24, GREEN)
        r2 = T("Si   band gap  about 0.6 eV   (DFT, PBE functional)", 24, BLUE)
        rows = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        rows.next_to(db, DOWN, buff=0.5)
        self.play(FadeIn(r1))
        self.play(FadeIn(r2))
        q = T("Same compound, two numbers. Which goes in the model?",
              24, RED, "BOLD").to_edge(DOWN, buff=0.4)
        self.play(Write(q))
        self.next_slide(notes="Let them argue briefly. Answer: depends on the "
                              "question. Experiment is the truth we care about "
                              "but is scarce and noisy; DFT is plentiful and "
                              "consistent but systematically biased for gaps.")


# ---- 3. The PBE band gap problem ------------------------------------------
class S03_PBEGap(Base):
    def construct(self):
        hd = header("DFT band gaps are systematically too small")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 9, 1], [0, 9, 1], "experimental gap (eV)",
                        "PBE gap (eV)", 5.4, 5.0, [0, 3, 6, 9], [0, 3, 6, 9])
        VGroup(ax, deco).move_to([-1.9, -0.75, 0])
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(9, 9), color=GREY)
        dl = T("perfect agreement", 20, GREY).next_to(ax.c2p(7.2, 7.9), LEFT, buff=0.1)
        self.play(Create(ax), FadeIn(deco), Create(diag), FadeIn(dl))
        self.next_slide(notes="Any point on the dashed line means DFT matches "
                              "experiment exactly.")

        data = [("Ge", 0.74, 0.0), ("Si", 1.17, 0.6), ("GaAs", 1.52, 0.5),
                ("ZnO", 3.44, 0.7), ("GaN", 3.5, 1.7), ("C", 5.48, 4.1),
                ("MgO", 7.8, 4.5), ("NaCl", 8.5, 5.0)]
        dots = VGroup()
        for name, e, p in data:
            d = Dot(ax.c2p(e, p), radius=0.09, color=BLUE)
            lab = T(name, 18, BLUE).next_to(d, DOWN + RIGHT * 0.3, buff=0.05)
            dots.add(VGroup(d, lab))
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.2))
        side = lines(["Every point sits", "below the line.",
                      "PBE gaps are often", "30 to 50% too low."], 22)
        side.move_to([3.4, 1.2, 0])
        self.play(FadeIn(side))
        self.next_slide(notes="Values are typical PBE numbers from the "
                              "literature, rounded; exact values depend on "
                              "structure and settings. Your DFT experience: "
                              "self-interaction error and the missing "
                              "derivative discontinuity. ZnO is extreme because "
                              "of the shallow Zn 3d states.")

        self.play(FadeOut(side))
        q = lines(["Cold call:", "Is this error random", "or systematic?",
                   "Why does it matter?"], 22)
        q[0].set_color(RED)
        q.move_to([3.4, 1.2, 0])
        self.play(FadeIn(q))
        self.next_slide(notes="Answer: systematic. A systematic error can be "
                              "learned and corrected, e.g. train a model on "
                              "(PBE gap, composition) to predict the "
                              "experimental gap. This is called delta "
                              "learning. A random error cannot be corrected, "
                              "only averaged.")
        fix = ax.plot(lambda x: 0.62 * x - 0.3, x_range=[0.6, 9],
                      color=ORANGE, stroke_width=5)
        fl = T("learned correction", 22, ORANGE).next_to(ax.c2p(9, 5.3), RIGHT,
                                                        buff=0.15)
        self.play(Create(fix), FadeIn(fl))
        self.next_slide()


# ---- 4. Messy data: spot the problems --------------------------------------
class S04_MessyData(Base):
    def construct(self):
        hd = header("Activity: spot the problems")
        self.play(FadeIn(hd))
        sub = T("A student merged gaps from three sources. Find four problems.",
                24, GREY)
        under(sub, hd, 0.35)
        self.play(FadeIn(sub))
        rows = [("#", "formula", "band gap", "unit", "source"),
                ("1", "Si", "1.12", "eV", "experiment"),
                ("2", "Si", "1120", "meV", "experiment"),
                ("3", "GaAs", "1.42", "eV", "experiment"),
                ("4", "AlAs", "0", "eV", "public dataset"),
                ("5", "Cu", "1.5", "eV", "DFT"),
                ("6", "TiO2", "3.0", "eV", "experiment"),
                ("7", "TiO2", "3.2", "eV", "experiment")]
        xs = [-4.9, -4.3, -2.5, -0.8, 0.4]
        table = VGroup()
        for i, r in enumerate(rows):
            y = 1.6 - i * 0.62
            row = VGroup(*[T(c, 24, BLUE if i == 0 else INK,
                             "BOLD" if i == 0 else "NORMAL").move_to([x, y, 0],
                                                                     aligned_edge=LEFT)
                           for c, x in zip(r, xs)])
            table.add(row)
        rule = Line([-5.0, 1.3, 0], [5.0, 1.3, 0], color=GREY)
        self.play(FadeIn(table[0]), Create(rule))
        self.play(LaggedStart(*[FadeIn(r) for r in table[1:]], lag_ratio=0.15))
        tip = T("Think alone for 1 minute, then compare with a neighbour.", 22, GREY)
        tip.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(tip))
        self.next_slide(notes="Answers: (a) rows 1 and 2 are the same value in "
                              "different units: a model sees 1120 as a huge "
                              "gap. (b) row 4: AlAs is a semiconductor, gap "
                              "about 2.2 eV; this 0 is a real error in the "
                              "dataset we use. (c) row 5: Cu is a metal, it "
                              "has no gap; a DFT 1.5 is impossible. (d) rows "
                              "6 and 7: TiO2 has polymorphs (rutile about 3.0, "
                              "anatase about 3.2); formula alone does not "
                              "identify the material. Bonus: mixing experiment "
                              "and DFT without a column saying which.")
        marks = [(2, "units"), (4, "wrong value"), (5, "metal has no gap"),
                 (6, "which polymorph?")]
        tags = VGroup()
        for idx, txt in marks:
            t = T(txt, 22, RED, "BOLD").move_to([5.0, table[idx][0].get_y(), 0],
                                                aligned_edge=RIGHT)
            tags.add(t)
        brace = Line(table[6][0].get_left() + LEFT * 0.15,
                     table[7][0].get_left() + LEFT * 0.15, color=RED,
                     stroke_width=5)
        self.play(FadeOut(tip), LaggedStart(*[FadeIn(t) for t in tags],
                                           lag_ratio=0.4), Create(brace))
        self.next_slide()


# ---- 5. Database landscape --------------------------------------------------
class S05_Databases(Base):
    def construct(self):
        hd = header("Where to find materials data")
        self.play(FadeIn(hd))
        l1 = T("Computed (DFT)", 26, BLUE, "BOLD")
        c1 = VGroup(card("Materials Project", 3.4, 0.8, size=24),
                    card("OQMD", 3.4, 0.8, size=24),
                    card("AFLOW", 3.4, 0.8, size=24),
                    card("JARVIS-DFT", 3.4, 0.8, size=24)).arrange(DOWN, buff=0.2)
        g1 = VGroup(l1, c1).arrange(DOWN, buff=0.3)
        l2 = T("Measured (experiment)", 26, GREEN, "BOLD")
        c2 = VGroup(card("ICSD (structures)", 3.4, 0.8, stroke=GREEN, size=24),
                    card("Handbooks, papers", 3.4, 0.8, stroke=GREEN, size=24),
                    card("NIST databases", 3.4, 0.8, stroke=GREEN, size=24),
                    card("Citrination (closed)", 3.4, 0.8, stroke=GREY, size=24,
                         color=GREY)).arrange(DOWN, buff=0.2)
        g2 = VGroup(l2, c2).arrange(DOWN, buff=0.3)
        VGroup(g1, g2).arrange(RIGHT, buff=1.0, aligned_edge=UP).move_to([0, -0.3, 0])
        self.play(FadeIn(g1))
        self.next_slide(notes="All four computed databases are free and use "
                              "mostly PBE or PBE+U. Materials Project holds "
                              "well over 150,000 inorganic compounds.")
        self.play(FadeIn(g2))
        self.next_slide(notes="Citrination is named in our outline. Its open "
                              "public database is no longer offered; Citrine "
                              "now sells an enterprise platform. Experimental "
                              "data is scarcer, scattered and often paywalled.")

        self.clear_all()
        hd2 = header("Before you trust a number, ask")
        qs = VGroup(
            card("1   How was it made?  (method, functional)", 9.0, 0.9, size=26),
            card("2   Under what conditions?  (0 K? room temperature?)", 9.0, 0.9,
                 size=26),
            card("3   Which structure?  (polymorph, defects)", 9.0, 0.9, size=26),
            card("4   In what units?", 9.0, 0.9, size=26),
        ).arrange(DOWN, buff=0.3)
        under(qs, hd2, 0.7)
        self.play(FadeIn(hd2))
        self.play(LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=0.3))
        nxt = T("Next: query the Materials Project and test PBE against experiment",
                24, BLUE, "BOLD").to_edge(DOWN, buff=0.35)
        self.play(Write(nxt))
        self.next_slide(notes="A Materials Project gap is a 0 K, perfect-crystal "
                              "PBE (or PBE+U) number. Switch to the notebook.")
