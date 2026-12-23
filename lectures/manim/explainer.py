"""Concept-explainer building blocks for MSE-242 decks (Manim + manim-slides).

Ported from the CHE-226 explainers (haiderejaz6/ChEProgDataSci, explainers/explainer_base.py)
and restyled with the MSE-242 look in mse242.py. One scene holds a whole lecture, so every
code chunk shares one namespace, top to bottom, like a notebook kernel.

The pattern for each idea: a picture, one to six lines of code, a click, then the real output.
Chunks run while the deck renders, so the numbers on screen are what Python printed.
"""
import contextlib
import io
import textwrap
import traceback

from manim import Code, Indicate, MarkupText, UL, UR
from mse242 import *
from mse242 import Base

MONO = "DejaVu Sans Mono"  # no ligatures, so code reads character for character
TOP = 2.75                 # first usable y under the header
BOTTOM = -3.5
LEFT_X = -FW / 2 + 0.6
BODY_W = FW - 1.2
LABELS = {"predict": "ACTIVITY: PREDICT, THEN RUN", "cold": "ACTIVITY: COLD CALL",
          "tps": "ACTIVITY: THINK, PAIR, SHARE", "bug": "ACTIVITY: SPOT THE BUG",
          "trace": "ACTIVITY: TRACE IT BY HAND"}


def run_cell(src, ns):
    """Execute a chunk in the shared namespace. Returns (printed lines, raised?)."""
    buf, err = io.StringIO(), False
    with contextlib.redirect_stdout(buf):
        try:
            exec(compile(src, "<cell>", "exec"), ns)
        except Exception as exc:  # noqa: BLE001 - shown on screen on purpose
            err = True
            print(traceback.format_exception_only(type(exc), exc)[-1].rstrip())
    return buf.getvalue().rstrip("\n").split("\n"), err


def M(s, size=26, color=INK):
    """Text with Pango markup: <b>bold</b>."""
    t = MarkupText(s, font=FONT, font_size=size, color=color)
    return t


def wrapped(s, size, chars):
    """Left-aligned lines of at most `chars` characters, all at one size. Explicit newlines are kept."""
    out = [w for part in s.split("\n") for w in textwrap.wrap(part, chars)]
    g = VGroup(*[M(x, size) for x in out]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    return g.scale_to_fit_width(BODY_W) if g.width > BODY_W else g


def tag(s, color=ORANGE):
    return Text(s, font=MONO, font_size=18, color=color, weight="BOLD")


def hbars(rows, unit=4.6, h=0.5, size=24, hidden=()):
    """Horizontal bars from (label, value, colour, text). Bars listed in hidden show a question mark."""
    g = VGroup()
    for i, (name, v, col, txt) in enumerate(rows):
        bar = Rectangle(width=max(v * unit, 0.03), height=h, fill_color=col, fill_opacity=1, stroke_width=0)
        bar.move_to([0, -i * (h + 0.22), 0], aligned_edge=LEFT)
        val = T(txt, size, col, "BOLD").next_to(bar, RIGHT, buff=0.2)
        q = T("?", size + 6, GREY, "BOLD").move_to([0.2, bar.get_y(), 0])
        lab = T(name, size).next_to([0, bar.get_y(), 0], LEFT, buff=0.25)
        if i in hidden:
            bar.set_opacity(0)
            val.set_opacity(0)
        else:
            q.set_opacity(0)
        g.add(VGroup(lab, bar, val, q))
    return g


def reveal(row):
    return [row[1].animate.set_opacity(1), row[2].animate.set_opacity(1), row[3].animate.set_opacity(0)]


def plot(xr, yr, xl, yl, xnum=None, ynum=None, w=8.0, h=1.9, size=18):
    """A wide, low axes group for use above code. Use .ax.c2p(x, y) to place marks, also after scaling."""
    ax, deco = axes(xr, yr, xl, yl, w, h, xnum=xnum, ynum=ynum, size=size)
    g = VGroup(ax, deco)
    g.ax = ax
    return g


def polyline(ax, xs, ys, color=BLUE, sw=5):
    pts = [ax.c2p(x, v) for x, v in zip(xs, ys)]
    return VGroup(*[Line(a, b, color=color, stroke_width=sw) for a, b in zip(pts, pts[1:])])


class Explainer(Base):
    """Base for a whole-lecture explainer scene. Subclasses write construct()."""

    skip_reversing = True

    def setup(self):
        super().setup()
        self.ns = {}
        self.hd = None

    def fresh(self, notes, title=None):
        """Start a new slide. Notes belong to the slide being started."""
        self.start_slide(notes)
        old = [m for m in self.mobjects if title is not None or m is not self.hd]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=0.35)
        if title is not None:
            self.hd = header(title)
            self.play(FadeIn(self.hd), run_time=0.3)

    def embed(self, scene):
        """Play an ordinary scene from the wNN.py files inside this deck."""
        self.start_slide()
        self.clear_all()
        self.hd = None
        scene.construct(self)

    def closing(self, points, worksheet, nxt):
        self.start_slide()
        self.clear_all()
        self.wrap(points, worksheet, nxt)

    def fit_check(self, mob, what):
        if mob.get_bottom()[1] < BOTTOM - 0.3 or mob.get_right()[0] > FW / 2 - 0.2 or mob.get_left()[0] < -FW / 2 + 0.2:
            print(f"!!! LAYOUT OVERFLOW: {what}: bottom {mob.get_bottom()[1]:.2f}, "
                  f"x {mob.get_left()[0]:.2f} to {mob.get_right()[0]:.2f}")

    # ------------------------------------------------------------ slides
    def concept(self, title, paras, notes=""):
        """Section opener: the idea in two to four plain sentences, before any code."""
        self.fresh(notes, title)
        ps = VGroup(*[M(p, 30) for p in paras]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        if ps.width > BODY_W:
            ps.scale_to_fit_width(BODY_W)
        g = VGroup(tag("CONCEPT"), ps).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        g.move_to([LEFT_X, TOP, 0], aligned_edge=UL)
        self.play(FadeIn(g[0]), LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in ps], lag_ratio=0.3), run_time=1)

    def activity_head(self, kind, prompt):
        g = VGroup(tag(LABELS[kind]), wrapped(prompt, 26, 62)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        return g.move_to([LEFT_X, TOP, 0], aligned_edge=UL)

    def question(self, kind, prompt, build, reveal, notes="", answer_notes=""):
        """A no-code activity: question and picture, think, click, answer."""
        self.fresh(notes)
        head = self.activity_head(kind, prompt)
        vis = build()
        if vis.width > BODY_W:
            vis.scale_to_fit_width(BODY_W)
        vis.next_to(head, DOWN, buff=0.45).set_x(0)
        hint = T("Think, then click", 22, GREY).move_to([0, BOTTOM + 0.1, 0])
        self.play(FadeIn(head), FadeIn(vis), FadeIn(hint), run_time=0.5)
        self.start_slide(answer_notes)
        self.play(FadeOut(hint), run_time=0.15)
        reveal(vis)

    def chunk(self, src, *, kind="demo", prompt="", visual=None, after=None, notes="", answer_notes="",
              title=None, gap=0.35):
        """Picture and code appear, click, then the real output and after(visual) animations.

        If the code leaves no room for a readable picture, the code comes first on its own and
        the click swaps it for the picture and the output.
        """
        src = textwrap.dedent(src).strip("\n")
        lines_, err = run_cell(src, self.ns)
        self.fresh(notes, title)
        intro, y = [], TOP
        if kind != "demo":
            head = self.activity_head(kind, prompt)
            intro.append(head)
            y = head.get_bottom()[1] - gap
        vis = visual() if visual else None
        code_ = Code(code_string=src, language="python", formatter_style="default", add_line_numbers=False,
                     background="rectangle",
                     background_config={"fill_color": "#F4F6FA", "stroke_color": "#9AA6BD", "stroke_width": 2},
                     paragraph_config={"font": MONO, "font_size": 24, "line_spacing": 0.85})
        for glyph in code_.code_lines.family_members_with_points():
            if glyph.get_fill_color().to_hex().upper() == "#FFFFFF":  # names have no colour in this style
                glyph.set_fill(INK)
        if code_.width > BODY_W:
            code_.scale_to_fit_width(BODY_W)
        rows = VGroup(*[Text(s if s.strip() else " ", font=MONO, font_size=26, color=RED if err else INK)
                        for s in lines_]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if rows.width > BODY_W - 0.6:
            rows.scale_to_fit_width(BODY_W - 0.6)
        # Shrink the code a little, then the picture, until picture + code + output fit.
        spare = (y - BOTTOM) - (rows.height + 0.4) - 0.45
        if vis is not None:
            if vis.width > BODY_W:
                vis.scale_to_fit_width(BODY_W)
            swap = (spare - gap - 0.88 * code_.height) / vis.height < 0.72
        else:
            swap = False
        if vis is not None and not swap:
            code_.scale(min(1, max(0.88, (spare - gap - vis.height) / code_.height)))
            vis.scale(min(1, (spare - gap - code_.height) / vis.height))
            vis.move_to([0, y, 0], aligned_edge=UP)
            intro.append(vis)
            y = vis.get_bottom()[1] - gap
        code_.move_to([LEFT_X, y, 0], aligned_edge=UL)
        box = RoundedRectangle(width=BODY_W, height=rows.height + 0.4, corner_radius=0.12, fill_color="#FFFFFF",
                               fill_opacity=1, stroke_color=RED if err else GREEN, stroke_width=3)
        box.move_to([0, code_.get_bottom()[1] - 0.45, 0], aligned_edge=UP)
        if swap:
            vis.scale(min(1.15, BODY_W / vis.width, (spare - 0.1) / vis.height))
            vis.move_to([0, y - 0.05, 0], aligned_edge=UP)
            box.move_to([0, vis.get_bottom()[1] - 0.5, 0], aligned_edge=UP)
        self.out_box = box  # after() can place a remark inside the output panel
        rows.move_to(box.get_left() + RIGHT * 0.3, aligned_edge=LEFT)
        lab = tag("Error" if err else "Out", RED if err else GREEN).next_to(box, UP, buff=0.07).align_to(box, LEFT)
        for m, w in ((code_, "code"), (box, "output"), *([(vis, "picture")] if vis is not None else [])):
            self.fit_check(m, f"{w} of {src.splitlines()[0][:40]!r}")
        self.play(*[FadeIn(m) for m in intro], FadeIn(code_), run_time=0.5)
        hint = T("Predict the output, then click" if kind != "demo" else "Click to run", 22, GREY)
        hint.move_to([0, max(code_.get_bottom()[1] - 0.6, BOTTOM + 0.1), 0] if swap else box)
        self.play(FadeIn(hint), run_time=0.2)
        self.start_slide(answer_notes or notes)
        self.play(FadeOut(hint), Indicate(code_, color=GREEN, scale_factor=1.02), run_time=0.35)
        if swap:
            self.play(FadeOut(code_), FadeIn(vis), run_time=0.5)
        self.play(Create(box), FadeIn(lab), FadeIn(rows), run_time=0.6)
        if after is not None:
            anims = after(vis)
            if anims:
                self.play(*anims, run_time=0.9)
        return vis
