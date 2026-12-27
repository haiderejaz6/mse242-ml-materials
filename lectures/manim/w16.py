"""MSE-242 Week 16 decks: Lecture 29 (inverse design, active learning), Lecture 30 (self-driving labs, wrap-up)."""
from mse242 import *
from manim import SurroundingRectangle, ReplacementTransform, Indicate, Polygon, CurvedArrow

TRUTH = [200, 245, 265, 250, 215, 205, 240, 320, 260, 210]


def round_table(means, stds, measured, highlight=None):
    head = ["x"] + [str(i) for i in range(10)]
    r1 = ["mean"] + [("" if i in measured else str(m)) for i, m in enumerate(means)]
    r2 = ["std"] + [("" if i in measured else str(s)) for i, s in enumerate(stds)]
    r3 = ["measured"] + [(str(measured[i]) if i in measured else "") for i in range(10)]
    fills = {}
    for i in measured:
        for r in (1, 2, 3):
            fills[(r, i + 1)] = "#EDEDED"
    if highlight is not None:
        for r in (0, 1, 2):
            fills[(r, highlight + 1)] = PALE
    return table([head, r1, r2, r3], [1.6] + [0.84] * 10, 0.6, 22, fills=fills)


# =============================== Lecture 29 ===============================
class L29_S1_Title(Base):
    def construct(self):
        self.title("Inverse Design and", "Generative Models", 29, 16,
                   "All semester we went from material to property. Today we turn the arrow round.")


class L29_S2_Inverse(Base):
    def construct(self):
        hd = header("Forward vs inverse")
        self.play(FadeIn(hd))
        m = card("material\n(composition,\nstructure)", 3.4, 1.5, size=24).move_to([-3.4, 0.9, 0])
        p = card("property\n(gap,\nhardness ...)", 3.4, 1.5, size=24).move_to([3.4, 0.9, 0])
        f = Arrow(m.get_right() + UP * 0.25, p.get_left() + UP * 0.25, buff=0.1, color=BLUE, stroke_width=6)
        fl = T("forward: weeks 1-15", 22, BLUE).next_to(f, UP, buff=0.15)
        self.play(FadeIn(m), FadeIn(p), GrowArrow(f), FadeIn(fl))
        self.next_slide(notes="Every model so far answers: given this material, what is its property?")
        i = Arrow(p.get_left() + DOWN * 0.25, m.get_right() + DOWN * 0.25, buff=0.1, color=ORANGE, stroke_width=6)
        il = T("inverse: what we want", 22, ORANGE).next_to(i, DOWN, buff=0.15)
        self.play(GrowArrow(i), FadeIn(il))
        self.next_slide(notes="Engineers usually want the inverse: give me a material with this property.")
        b = bullets(["Search: predict for many candidates, keep the best (screening)",
                     "Active learning: let the model choose the next experiment",
                     "Generate: a model that writes new structures directly"], 24)
        b.move_to([0, -2.2, 0]); keep_in(b)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="Three routes, in order of ambition. Today: mostly the second, then a look at the third.")


class L29_S3_Uncertain(Base):
    def construct(self):
        hd = header("A model that knows what it does not know")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 9, 1], [150, 350, 50], "composition x", "hardness (HV)", 6.0, 3.8,
                        xnum=list(range(0, 10, 3)), ynum=[200, 300])
        plot_left(ax, deco, -1.8, -0.6)
        meas = {1: 245, 3: 250, 9: 210}
        mean = [240, 245, 249, 250, 245, 239, 234, 227, 216, 210]
        std = [29, 4, 18, 4, 29, 43, 45, 43, 30, 4]
        up = [ax.c2p(i, mean[i] + std[i]) for i in range(10)]
        dn = [ax.c2p(i, mean[i] - std[i]) for i in range(10)][::-1]
        band = Polygon(*up, *dn, fill_color=BLUE, fill_opacity=0.15, stroke_width=0)
        ml = VGroup(*[Line(ax.c2p(i, mean[i]), ax.c2p(i + 1, mean[i + 1]), color=BLUE, stroke_width=4) for i in range(9)])
        self.play(Create(ax), FadeIn(deco))
        dots = VGroup(*[Dot(ax.c2p(k, v), radius=0.11, color=INK) for k, v in meas.items()])
        self.play(FadeIn(dots))
        self.ask("Where would\nyou trust a\nprediction least?", 0.6, 3.6, 2.8,
                 notes="Three alloys measured. Same story as the worksheet: ten compositions, x = 0 to 9.")
        self.play(Create(ml), FadeIn(band))
        txt = lines(["line: predicted mean", "band: ± 1 std", "", "narrow near data,", "wide far away"], 22)
        txt[0].set_color(BLUE)
        txt.move_to([3.9, 0.6, 0]); keep_in(txt)
        self.play(FadeIn(txt))
        self.next_slide(notes="A Gaussian process (or an ensemble of forests) gives a mean and a standard deviation. "
                              "Uncertainty is small near measured points and large in unexplored regions.")


class L29_S4_UCB(Base):
    def construct(self):
        hd = header("Exploit or explore?")
        self.play(FadeIn(hd))
        eq = card("UCB score = mean + 1 × std", 6.6, 0.9, size=28)
        under(eq, hd, 0.5)
        self.play(FadeIn(eq))
        tb = round_table([240, 245, 249, 250, 245, 239, 234, 227, 216, 210],
                         [29, 0, 18, 0, 29, 43, 45, 43, 30, 0], {1: 245, 3: 250, 9: 210})
        tb.next_to(eq, DOWN, buff=0.5).set_x(0); keep_in(tb)
        self.play(FadeIn(tb))
        self.next_slide(notes="Round 1, the same numbers as on the worksheet. Let pairs compute the UCB row first.")
        b = bullets(["Exploit: highest mean. Safe, but may get stuck", "Explore: highest std. Learns most, may waste a run",
                     "UCB: a balance; the 1 is a knob"], 24)
        b.next_to(tb, DOWN, buff=0.5).set_x(0); keep_in(b)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="Answer after the pairs finish: exploit picks x = 2 (249); UCB picks x = 5 (239 + 43 = 282). "
                              "Reveal: x = 5 measures 205 HV. A 'bad' result, but very informative.")


class L29_S5_Round2(Base):
    def construct(self):
        hd = header("Round 2: the model has learned from x = 5")
        self.play(FadeIn(hd))
        res = T("Round 1: x = 5 measured 205 HV", 26, ORANGE, "BOLD")
        under(res, hd, 0.5)
        self.play(FadeIn(res))
        tb = round_table([236, 0, 254, 0, 227, 0, 205, 213, 213, 0], [29, 0, 17, 0, 17, 0, 29, 40, 30, 0],
                         {1: 245, 3: 250, 5: 205, 9: 210})
        tb.next_to(res, DOWN, buff=0.5).set_x(0); keep_in(tb)
        self.play(FadeIn(tb))
        self.next_slide(notes="Students copy these into their sheet and compute UCB. Note how x = 4 and x = 6 dropped: "
                              "the low result at x = 5 pulled its neighbours down.")
        tb2 = round_table([236, 0, 254, 0, 227, 0, 205, 213, 213, 0], [29, 0, 17, 0, 17, 0, 29, 40, 30, 0],
                          {1: 245, 3: 250, 5: 205, 9: 210}, highlight=2).move_to(tb)
        ans = T("Highest UCB: x = 2 (271) → make it → 265 HV", 24, GREEN).next_to(tb, DOWN, buff=0.5)
        keep_in(ans)
        self.play(ReplacementTransform(tb, tb2), FadeIn(ans))
        self.next_slide(notes="UCB scores: x0 265, x2 271, x4 244, x6 234, x7 253, x8 243. x = 2 gives 265 HV: new best.")


class L29_S6_Round3(Base):
    def construct(self):
        hd = header("Round 3")
        self.play(FadeIn(hd))
        res = T("Round 2: x = 2 measured 265 HV (best so far)", 26, ORANGE, "BOLD")
        under(res, hd, 0.5)
        self.play(FadeIn(res))
        means = [227, 0, 0, 0, 219, 0, 212, 219, 215, 0]
        stds = [23, 0, 0, 0, 13, 0, 28, 40, 30, 0]
        meas = {1: 245, 2: 265, 3: 250, 5: 205, 9: 210}
        tb = round_table(means, stds, meas)
        tb.next_to(res, DOWN, buff=0.5).set_x(0); keep_in(tb)
        self.play(FadeIn(tb))
        self.next_slide(notes="Compute UCB again. The peak near x = 2 to 3 is now well known, so std there is gone.")
        tb2 = round_table(means, stds, meas, highlight=7).move_to(tb)
        ans = T("Highest UCB: x = 7 (259) → make it → 320 HV!", 26, GREEN, "BOLD").next_to(tb, DOWN, buff=0.5)
        keep_in(ans)
        self.play(ReplacementTransform(tb, tb2), FadeIn(ans))
        self.next_slide(notes="UCB scores: x0 250, x4 232, x6 240, x7 259, x8 245. x = 7 is the hidden best alloy.")
        msg = card("Exploit alone stayed near x = 2 and finished at 265.\nExploring found 320 in three runs.",
                   FW - 1.2, 1.2, fill=PALE, stroke=ORANGE, size=24).next_to(ans, DOWN, buff=0.45)
        self.play(FadeIn(msg))
        self.next_slide(notes="This is Bayesian optimisation. Each experiment costs days, so choosing well matters "
                              "more than modelling perfectly.")


class L29_S7_Generate(Base):
    def construct(self):
        hd = header("Generative models: write the material")
        self.play(FadeIn(hd))
        boxes, arrows = flow(["target:\ngap 1.5 eV,\nstable", "generative\nmodel", "1,000 new\nstructures",
                              "ML potential\n+ DFT check", "make the\nbest few"], 1.85, 1.4, 20, 0.25,
                             fills=[PALE, LIGHT, LIGHT, LIGHT, "#E8F5E9"])
        boxes.move_to([0, 0.9, 0]); keep_in(boxes)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.03, color=GREY,
                                stroke_width=3, max_tip_length_to_length_ratio=0.4) for i in range(4)])
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.2), *[GrowArrow(a) for a in arrows])
        self.next_slide(notes="Diffusion models, the same family as image generators, can produce crystal structures "
                              "conditioned on a property. Example: MatterGen (Microsoft, Nature 2025).")
        self.ask("Of 1,000 generated structures, how many will be new,\nstable and possible to make?", -2.1,
                 notes="Take a few guesses. It depends on the model and the filter, but it is a small part.")
        b = bullets(["MatterGen (2025): 61% new, 75% within 0.1 eV/atom of the hull",
                     "But only 3% below the hull: filter with week 15 tools",
                     "Making them is still the hard part"], 24)
        b.move_to([0, -2.1, 0]); keep_in(b)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="MatterGen numbers: Zeni et al., Nature 2025, DFT on 1,024 generated structures, measured against "
                              "their largest hull (Alex-MP-ICSD). Within 0.1 eV/atom is a generous limit: lecture 28 needed about "
                              "0.01. They made one, TaCr2O6: target bulk modulus 200 GPa, measured 158 ± 11, and disordered. "
                              "Generative models propose; potentials and DFT dispose; the lab decides.")


class L29_S8_Wrap(Base):
    def construct(self):
        self.wrap(["Inverse design: from target property to material",
                   "UCB balances exploiting the mean and exploring the std",
                   "Generative models propose; ML potentials and DFT filter"],
                  "choose the next experiment (three rounds)", "self-driving labs and the whole course")


# =============================== Lecture 30 ===============================
class L30_S1_Title(Base):
    def construct(self):
        self.title("Self-Driving Labs", "and Course Wrap-Up", 30, 16,
                   "Last lecture. Close the loop, then look back over the semester.")


class L30_S2_Loop(Base):
    def construct(self):
        hd = header("Close the loop: a self-driving lab")
        self.play(FadeIn(hd))
        names = [("plan", "model picks the\nnext sample"), ("make", "robot\nsynthesis"),
                 ("measure", "XRD, images,\nproperties"), ("learn", "retrain the\nmodel")]
        pos = [[0, 1.3, 0], [3.0, -0.6, 0], [0, -2.5, 0], [-3.0, -0.6, 0]]
        cards = VGroup()
        for (n, d), p in zip(names, pos):
            c = card(n.upper() + "\n" + d, 3.0, 1.5, size=22).move_to(p)
            c[1][0].set_color(BLUE)
            cards.add(c)
        arrows = VGroup(*[CurvedArrow(cards[i].get_center() + (np.array(pos[(i + 1) % 4]) - np.array(pos[i])) * 0.33,
                                      cards[(i + 1) % 4].get_center() - (np.array(pos[(i + 1) % 4]) - np.array(pos[i])) * 0.33,
                                      angle=-0.6, color=ORANGE, stroke_width=5) for i in range(4)])
        for k in range(4):
            self.play(FadeIn(cards[k]), run_time=0.5)
            self.play(Create(arrows[k]), run_time=0.4)
        self.next_slide(notes="Last lecture's active learning with a robot doing the making and measuring. Worksheet Q2 "
                              "asks which week of the course each stage uses: let them map it before you say.")


class L30_S3_ALab(Base):
    def construct(self):
        hd = header("A real one: A-Lab (Berkeley, 2023)")
        self.play(FadeIn(hd))
        claim = card("Claim in 2023: 41 new inorganic compounds\nmade in 17 days, with no human in the loop", FW - 1.2, 1.3,
                     fill=LIGHT, size=26)
        under(claim, hd, 0.5)
        self.play(FadeIn(claim))
        self.next_slide(notes="Szymanski et al., Nature 2023. Targets chosen from Materials Project and Google's GNoME "
                              "predictions; recipes from text-mined literature; phases identified by ML from XRD.")
        q = T("What would you ask before believing it?", 28, ORANGE, "BOLD").next_to(claim, DOWN, buff=0.4)
        self.play(FadeIn(q))
        self.next_slide(notes="Pause. Let pairs suggest questions (worksheet Q3) before showing the next part.")
        b = bullets(["How were phases identified? Did an expert check the XRD fits?",
                     "Were they really new, or known or disordered compounds?",
                     "How many attempts failed? Is the data open?"], 24)
        b.next_to(q, DOWN, buff=0.35); keep_in(b)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="A 2024 critique (Leeman et al., PRX Energy) argued that none of the materials was new: the "
                              "automatic XRD fits were not reliable, and disorder was ignored. Ask what the authors should do next.")
        fixed = card("Correction in Nature, January 2026: 36 of 40 confirmed,\n4 cannot be decided from XRD alone. "
                     "\"New\" meant\nnew to the platform, not necessarily new to science.", FW - 1.2, 1.5,
                     fill=PALE, stroke=ORANGE, size=24).next_to(b, DOWN, buff=0.35)
        self.play(FadeIn(fixed))
        self.next_slide(notes="Author Correction, 19 January 2026. The four unclear ones are no longer counted. One more compound "
                              "(Zn2Cr3FeO8) was taken out because it had been in the training data by mistake: leakage, lecture 15. "
                              "The automation still worked, and the authors checked again in public. The lesson is the habits "
                              "from this course: check the data, the labels and the baseline.")


class L30_S4_Course(Base):
    def construct(self):
        hd = header("The whole course in one line")
        self.play(FadeIn(hd))
        labels = ["data", "features", "model", "judge", "decide"]
        boxes, arrows = flow(labels, 1.7, 0.9, 24, 0.35)
        boxes.move_to([0, 1.2, 0]); keep_in(boxes)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.04, color=GREY,
                                stroke_width=4, max_tip_length_to_length_ratio=0.4) for i in range(4)])
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.2), *[GrowArrow(a) for a in arrows])
        weeks = ["wk 2", "wk 3, 10, 14", "wk 4-8,\n12-15", "wk 5, 6, 8", "wk 16"]
        wl = VGroup(*[VGroup(*[T(s, 20, GREY) for s in w.split("\n")]).arrange(DOWN, buff=0.05).next_to(boxes[k], DOWN, buff=0.25)
                      for k, w in enumerate(weeks)])
        self.play(FadeIn(wl))
        self.next_slide(notes="Every project in this field has these five boxes. The worksheet concept map fills in "
                              "the detail.")
        back = CurvedArrow(boxes[4].get_bottom() + DOWN * 1.0, boxes[0].get_bottom() + DOWN * 1.0, angle=-0.5,
                           color=ORANGE, stroke_width=5)
        bl = T("new data closes the loop", 22, ORANGE).next_to(back, DOWN, buff=0.15)
        self.play(Create(back), FadeIn(bl))
        self.next_slide(notes="And the decision produces new data, which is where today started.")


class L30_S5_Habits(Base):
    def construct(self):
        hd = header("Five habits to keep")
        self.play(FadeIn(hd))
        b = bullets(["Split first; never let test data leak in",
                     "Beat a dumb baseline before you celebrate",
                     "Report mean ± spread, not one lucky run",
                     "Start with the simplest model that could work",
                     "Trust a model to rank; verify before you claim"], 28, buff=0.45)
        under(b, hd, 0.7)
        for x in b:
            self.play(FadeIn(x), run_time=0.6)
        self.next_slide(notes="If they remember nothing else, these five save them from most published mistakes.")


class L30_S6_Next(Base):
    def construct(self):
        hd = header("Where to go next")
        self.play(FadeIn(hd))
        tb = table([["to", "use"],
                    ["keep learning", "Géron, Hands-On ML (2025); StatQuest videos"],
                    ["benchmark", "Matbench, Matbench Discovery"],
                    ["get data", "Materials Project, JARVIS, OQMD"],
                    ["run potentials", "ASE + MACE or CHGNet"],
                    ["read", "Butler et al., Nature 2018 (review)"]], [2.8, 7.0], 0.68, 22)
        under(tb, hd, 0.6); keep_in(tb)
        for r in tb:
            self.play(FadeIn(r), run_time=0.4)
        self.next_slide(notes="All free except the book. Point them at the course site, which stays up.")


class L30_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Self-driving labs close the plan-make-measure-learn loop",
                   "Be sceptical of automated claims: check data and labels",
                   "Data, features, model, judge, decide: the whole course"],
                  "the whole course on one page (concept map)", "final exam; good luck with your projects")
