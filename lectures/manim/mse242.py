"""Shared style for MSE-242 Manim decks (4:3, white, NUST blue, Inter, no LaTeX)."""
import math
import os
import re

import numpy as np
from manim import (
    Arrow, Axes, Circle, Create, DashedLine, Dot, DOWN, FadeIn, FadeOut, GrowArrow,
    LaggedStart, LEFT, Line, ORIGIN, Rectangle, RIGHT, RoundedRectangle, Square,
    Text, Transform, UP, VGroup, Write, config,
)
from manim_slides import Slide

DRAFT = "MSE242_DRAFT" in os.environ  # set by build_deck.sh --draft
config.pixel_width = 640 if DRAFT else 1440
config.pixel_height = 480 if DRAFT else 1080
config.frame_height = 8.0
config.frame_width = 8.0 * 4 / 3
config.background_color = "#FFFFFF"

BLUE = "#0B3D91"
ORANGE = "#D9822B"
GREEN = "#2E7D32"
RED = "#C62828"
INK = "#1A1A1A"
GREY = "#6B6B6B"
LIGHT = "#E8EEF8"
PALE = "#FFF6E8"
FONT = "Inter"
FW = config.frame_width


_SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def T(s, size=32, color=INK, weight="NORMAL"):
    # Inter turns "2 x1" into "2 ×1"; write variable indices as subscripts instead
    s = re.sub(r"(?<![A-Za-z])x([0-9])", lambda m: "x" + m.group(1).translate(_SUB), s)
    t = Text(s, font=FONT, font_size=size, color=color, weight=weight)
    if t.width > FW - 1.2:
        t.scale_to_fit_width(FW - 1.2)
    return t


def header(s):
    h = T(s, 36, BLUE, "BOLD").to_edge(UP, buff=0.5).to_edge(LEFT, buff=0.6)
    rule = Line(LEFT, RIGHT, color=BLUE, stroke_width=4)
    rule.set_width(FW - 1.2).next_to(h, DOWN, buff=0.15).align_to(h, LEFT)
    return VGroup(h, rule)


def card(text, w=4.6, h=1.0, fill=LIGHT, stroke=BLUE, size=26, color=INK, weight="NORMAL"):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.15, stroke_color=stroke,
                           stroke_width=3, fill_color=fill, fill_opacity=1)
    label = VGroup(*[T(s, size, color, weight) for s in text.split("\n")]).arrange(DOWN, buff=0.08)
    if label.width > w - 0.3:
        label.scale_to_fit_width(w - 0.3)
    if label.height > h - 0.2:
        label.scale_to_fit_height(h - 0.2)
    return VGroup(box, label.move_to(box))


def lines(strs, size=26, color=INK, buff=0.18):
    items = [T(s, size, color) if s else
             Rectangle(width=0.1, height=size / 80, stroke_width=0, fill_opacity=0)
             for s in strs]
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def bullets(strs, size=26, color=INK, buff=0.28, dot=BLUE):
    rows = []
    for s in strs:
        d = Dot(radius=0.06, color=dot)
        t = T(s, size, color)
        rows.append(VGroup(d, t).arrange(RIGHT, buff=0.22, aligned_edge=UP))
        d.shift(DOWN * 0.1)
    return VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def under(mob, hd, buff=0.5):
    return mob.next_to(hd, DOWN, buff=buff).align_to(hd, LEFT)


def table(rows, col_w=1.6, row_h=0.6, size=22, header_row=True, fills=None):
    """rows: list of lists of strings. Returns VGroup of cell groups, indexable [r][c]."""
    out = VGroup()
    for r, row in enumerate(rows):
        rg = VGroup()
        for c, s in enumerate(row):
            w = col_w[c] if isinstance(col_w, (list, tuple)) else col_w
            hdr = header_row and r == 0
            fill = LIGHT if hdr else "#FFFFFF"
            if fills and (r, c) in fills:
                fill = fills[(r, c)]
            box = Rectangle(width=w, height=row_h, stroke_color="#9AA6BD", stroke_width=2,
                            fill_color=fill, fill_opacity=1)
            t = T(s, size, BLUE if hdr else INK, "BOLD" if hdr else "NORMAL")
            if t.width > w - 0.15:
                t.scale_to_fit_width(w - 0.15)
            rg.add(VGroup(box, t.move_to(box)))
        rg.arrange(RIGHT, buff=0)
        out.add(rg)
    out.arrange(DOWN, buff=0)
    return out


def flow(labels, w=2.4, h=0.9, size=22, buff=0.5, direction=RIGHT, fills=None):
    boxes = VGroup(*[card(s, w, h, size=size, fill=(fills[i] if fills else LIGHT))
                     for i, s in enumerate(labels)])
    boxes.arrange(direction, buff=buff)
    arrows = VGroup(*[Arrow(boxes[i].get_edge_center(direction), boxes[i + 1].get_edge_center(-direction),
                            buff=0.08, color=GREY, stroke_width=4, max_tip_length_to_length_ratio=0.35)
                      for i in range(len(boxes) - 1)])
    return boxes, arrows


def axes(xr, yr, xl, yl, xlen=6.0, ylen=4.5, xnum=None, ynum=None, size=20):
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


def neuron(label, color=BLUE, r=0.32, size=22):
    c = Circle(radius=r, color=color, fill_color=color, fill_opacity=1)
    return VGroup(c, T(label, size, "#FFFFFF", "BOLD").move_to(c))


def next_slide_after(self, *args, notes="", **kwargs):
    """next_slide() whose notes belong to the slide just finished.

    manim-slides gives notes to the slide that is about to start. These decks write
    next_slide(notes=...) at the end of what the notes describe, so without this the notes
    show one click late and the last ones of every scene are lost.
    """
    if notes:
        drawn = self._current_animation > self._start_animation
        done = self._base_slide_config if drawn or not self._slides else self._slides[-1]
        done.notes = done.notes or notes
    Slide.next_slide(self, *args, **kwargs)


class Base(Slide):
    max_duration_before_split_reverse = None
    next_slide = next_slide_after

    def start_slide(self, notes=""):
        """Plain manim-slides behaviour: notes go to the slide being started."""
        Slide.next_slide(self, notes=notes)

    def clear_all(self):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)

    def title(self, l1, l2, lecture, week, notes=""):
        band = Rectangle(width=FW, height=3.2, fill_color=BLUE, fill_opacity=1, stroke_width=0)
        t = VGroup(T(l1, 50, "#FFFFFF", "BOLD"), T(l2, 50, "#FFFFFF", "BOLD"))
        t.arrange(DOWN, buff=0.2).move_to(band)
        if t.width > FW - 1:
            t.scale_to_fit_width(FW - 1)
        sub = T(f"MSE-242  |  Lecture {lecture}  |  Week {week}", 30, GREY).next_to(band, DOWN, buff=0.6)
        self.play(FadeIn(band), Write(t), run_time=1.5)
        self.play(FadeIn(sub))
        self.next_slide(notes=notes)

    def ask(self, text, y=-3.4, x=0, w=FW - 1.2, notes=""):
        """Guess-first pause: show a question over an empty part of the slide, wait for a click, remove it."""
        n = text.count("\n") + 1
        q = card(text, w, 0.45 + 0.42 * n, fill=PALE, stroke=ORANGE, size=26).move_to([x, y, 0])
        self.play(FadeIn(q))
        self.next_slide(notes=notes)
        self.play(FadeOut(q), run_time=0.4)

    def guess(self, title, question, options=(), notes=""):
        """A slide that only asks. The next slide holds the answer."""
        hd = header(title)
        tag = under(T("GUESS FIRST", 20, ORANGE, "BOLD"), hd, 0.3)
        q = lines(question, 30, buff=0.22).next_to(tag, DOWN, buff=0.5).align_to(hd, LEFT)
        self.play(FadeIn(hd), FadeIn(tag), FadeIn(q))
        last = q
        if options:
            last = VGroup(*[card(f"{k}   {o}", FW - 1.2, 0.8, size=26) for k, o in zip("ABCD", options)]).arrange(DOWN, buff=0.22)
            last.next_to(q, DOWN, buff=0.6 if len(question) < 3 else 0.4).align_to(hd, LEFT)
            self.play(LaggedStart(*[FadeIn(c) for c in last], lag_ratio=0.2))
        self.play(FadeIn(T("Commit to an answer, then click", 24, GREY).next_to(last, DOWN, buff=0.6 if len(question) < 3 else 0.3).set_x(0)))
        self.next_slide(notes=notes)

    def wrap(self, points, worksheet, nxt, notes=""):
        hd = header("Today in three lines")
        self.play(FadeIn(hd))
        b = bullets(points, 28)
        if b.width > FW - 1.2:
            b.scale_to_fit_width(FW - 1.2)
        under(b, hd, 0.6)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3), run_time=2)
        ws = card("Worksheet: " + worksheet, FW - 1.2, 1.0, fill=PALE, stroke=ORANGE, size=26)
        ws.next_to(b, DOWN, buff=0.7).align_to(hd, LEFT)
        nx = T("Next: " + nxt, 24, GREY).next_to(ws, DOWN, buff=0.4).align_to(hd, LEFT)
        self.play(FadeIn(ws), FadeIn(nx))
        self.next_slide(notes=notes or "Hand out the worksheet. Pairs, no laptops, about 12 minutes. "
                        "Cold-call two pairs for answers at the end.")


def keep_in(mob, margin=0.3):
    """Scale down and shift a mobject so it lies inside the frame horizontally."""
    lim = FW / 2 - margin
    if mob.width > 2 * lim:
        mob.scale_to_fit_width(2 * lim)
    if mob.get_left()[0] < -lim:
        mob.shift(RIGHT * (-lim - mob.get_left()[0]))
    if mob.get_right()[0] > lim:
        mob.shift(LEFT * (mob.get_right()[0] - lim))
    return mob


def side(mob, ref, buff=0.5, margin=0.3):
    """Place mob to the right of ref, top-aligned, shrinking it to fit the frame."""
    mob.next_to(ref, RIGHT, buff=buff).align_to(ref, UP)
    room = FW / 2 - margin - mob.get_left()[0]
    if mob.width > room:
        left = mob.get_left()[0]
        mob.scale(room / mob.width)
        mob.align_to(ref, UP).shift(RIGHT * (left - mob.get_left()[0]))
    return mob


def plot_left(ax, deco, x=-2.2, y=-0.8):
    """Position an axes group on the left and keep its labels inside the frame."""
    g = VGroup(ax, deco).move_to([x, y, 0])
    keep_in(g)
    return g


def code(src, size=22, w=None):
    """Monospace code block on a pale panel. src: multi-line string (leading spaces kept)."""
    srcs = src.split("\n")
    rows = VGroup(*[Text(s.strip() if s.strip() else ".", font="JetBrains Mono", font_size=size,
                         color=INK if s.strip() else "#F4F6FA") for s in srcs])
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    cw = Text("0" * 20, font="JetBrains Mono", font_size=size).width / 20
    for r, s in zip(rows, srcs):
        r.shift(RIGHT * cw * (len(s) - len(s.lstrip(" "))))
    if rows.width > FW - 1.6:
        rows.scale_to_fit_width(FW - 1.6)
    box = RoundedRectangle(width=(w or rows.width + 0.5), height=rows.height + 0.45, corner_radius=0.12,
                           stroke_color="#9AA6BD", stroke_width=2, fill_color="#F4F6FA", fill_opacity=1)
    rows.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.25)
    return VGroup(box, rows)


def curve(ax, f, x0, x1, color=BLUE, n=80, sw=5):
    xs = np.linspace(x0, x1, n)
    pts = [ax.c2p(x, f(x)) for x in xs]
    return VGroup(*[Line(pts[i], pts[i + 1], color=color, stroke_width=sw) for i in range(n - 1)])
