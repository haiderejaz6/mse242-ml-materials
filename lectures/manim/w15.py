"""MSE-242 Week 15 decks: Lecture 27 (DFT to ML potentials), Lecture 28 (universal potentials)."""
from mse242 import *
from manim import SurroundingRectangle, ReplacementTransform, Indicate, DashedVMobject, Polygon


# =============================== Lecture 27 ===============================
class L27_S1_Title(Base):
    def construct(self):
        self.title("From DFT to", "Machine-Learned Potentials", 27, 15,
                   "Everything so far predicted one property per material. "
                   "Now we predict the energy of any arrangement of atoms.")


class L27_S2_Gap(Base):
    def construct(self):
        hd = header("The gap ML potentials fill")
        self.play(FadeIn(hd))
        tb = table([["method", "accuracy", "atoms", "time scale"],
                    ["DFT", "high", "~100s", "picoseconds"],
                    ["classical potential", "one system,\nhand-fitted", "millions", "nanoseconds+"],
                    ["ML potential", "near DFT", "10,000s+", "nanoseconds"]], [3.2, 2.4, 1.9, 2.3], 0.8, 22,
                   fills={(3, 0): PALE, (3, 1): PALE, (3, 2): PALE, (3, 3): PALE})
        under(tb, hd, 0.6); keep_in(tb)
        for r in tb[:3]:
            self.play(FadeIn(r), run_time=0.5)
        self.next_slide(notes="DFT cost grows as N cubed. Classical potentials (EAM, Tersoff) are fast but fitted for "
                              "one system and limited in accuracy.")
        self.play(FadeIn(tb[3]))
        msg = card("Learn E(atom positions) from DFT,\nthen run it at classical-potential speed.", FW - 1.2, 1.2,
                   fill=PALE, stroke=ORANGE, size=26).next_to(tb, DOWN, buff=0.5)
        self.play(FadeIn(msg))
        self.next_slide(notes="Cost grows linearly with atoms because each atom only sees its neighbours within a "
                              "cutoff. The worksheet works out the numbers.")


class L27_S3_Force(Base):
    def construct(self):
        hd = header("Force = minus the slope of the energy")
        self.play(FadeIn(hd))
        ax, deco = axes([0.8, 3.2, 0.4], [-1.2, 1.5, 0.5], "distance between two atoms (Å)", "energy (eV)", 5.6, 4.0,
                        xnum=[1, 2, 3], ynum=[-1, 0, 1])
        plot_left(ax, deco, -2.2, -0.8)
        lj = lambda r: 4 * 0.9 * ((1.0 / r) ** 12 - (1.0 / r) ** 6) * 1.0
        r0 = 1.0 * 2 ** (1 / 6)
        E = lambda r: 0.9 * ((r0 / r) ** 12 - 2 * (r0 / r) ** 6)
        c = curve(ax, lambda r: min(E(r), 1.5), 0.96, 3.2, BLUE, 120)
        self.play(Create(ax), FadeIn(deco), Create(c))
        self.ask("Atoms at\n1.05 Å, then\nat 1.6 Å:\nwhich way does\neach pair move?", 0.2, 3.7, 3.0,
                 notes="Pair energy of two atoms: repulsive when squeezed, weakly attractive when pulled apart, minimum at the bond "
                       "length. Think of a ball rolling on the curve.")
        info = VGroup()
        for r, col, lab in [(1.05, RED, "squeezed:\npushed apart"), (1.6, GREEN, "stretched:\npulled together")]:
            d = Dot(ax.c2p(r, E(r)), radius=0.1, color=col)
            slope = (E(r + 1e-4) - E(r - 1e-4)) / 2e-4
            direction = RIGHT if slope < 0 else LEFT
            a = Arrow(d.get_center(), d.get_center() + direction * 1.0, buff=0, color=col, stroke_width=6)
            self.play(FadeIn(d), GrowArrow(a))
            t = card(lab, 2.6, 0.95, fill="#FFFFFF", stroke=col, size=22, color=col)
            info.add(t)
        info.arrange(DOWN, buff=0.3)
        side(info, ax, 0.5)
        self.play(FadeIn(info))
        self.next_slide(notes="F = -dE/dx. Downhill slope to the right means force to the right. In an ML potential the "
                              "force comes out of the energy model by backprop: autograd again.")
        eq = T("F = - dE/dx", 30, ORANGE, "BOLD").next_to(info, DOWN, buff=0.5)
        self.play(Write(eq))
        self.next_slide(notes="Forces from the gradient of one energy model are automatically consistent: energy is "
                              "conserved in MD.")


class L27_S3b_MDStep(Base):
    def construct(self):
        hd = header("What one molecular dynamics step does")
        self.play(FadeIn(hd))
        boxes, _ = flow(["positions", "forces\nF = -dE/dx", "acceleration\na = F / m", "move each atom\nfor 1 fs"], 2.25, 1.2, 22, 0.3)
        boxes.move_to([0, 1.3, 0])
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.03, color=GREY, stroke_width=4,
                                max_tip_length_to_length_ratio=0.4) for i in range(3)])
        back = Arrow(boxes[3].get_bottom(), boxes[0].get_bottom(), buff=0.1, color=ORANGE, stroke_width=4, path_arc=-0.7,
                     max_tip_length_to_length_ratio=0.05)
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.3), *[GrowArrow(a) for a in arrows])
        self.play(Create(back))
        self.ask("1 fs per step. How many force calculations\nfor one nanosecond?", -2.6, notes="1 ns = 1,000,000 fs.")
        res = lines(["1 ns = 1,000,000 steps, so 1,000,000 force calculations", "DFT at 1 minute each: about 2 years",
                     "ML potential at 10 ms each: about 3 hours"], 26)
        res[1].set_color(RED); res[2].set_color(GREEN)
        res.move_to([0, -2.2, 0])
        self.play(LaggedStart(*[FadeIn(r) for r in res], lag_ratio=0.4))
        self.next_slide(notes="Newton's second law, over and over. The times per calculation are round numbers for illustration; they depend on "
                              "the number of atoms and the computer. This is why the force is the number that must be fast.")


class L27_S4_Local(Base):
    def construct(self):
        hd = header("Energy = sum of atom energies")
        self.play(FadeIn(hd))
        rng = np.random.default_rng(5)
        pts = []
        for i in range(6):
            for j in range(5):
                pts.append([-4.4 + 0.8 * i + rng.normal(0, 0.08), 1.4 - 0.8 * j + rng.normal(0, 0.08), 0])
        atoms = VGroup(*[Dot(p, radius=0.16, color=BLUE) for p in pts])
        self.play(FadeIn(atoms))
        k = 14
        atoms[k].set_color(ORANGE)
        rc = DashedVMobject(Circle(radius=1.25, color=ORANGE, stroke_width=3).move_to(pts[k]), num_dashes=30)
        self.play(Create(rc), atoms[k].animate.scale(1.4))
        txt = lines(["Each atom: look at", "neighbours inside a", "cutoff (~5-6 Å)", "",
                     "→ graph network (L26)", "→ atom energy Eᵢ", "", "E = E₁ + E₂ + ... + Eₙ", "F = -dE/dx (autograd)"], 24)
        txt[4].set_color(ORANGE); txt[7].set_color(BLUE); txt[8].set_color(BLUE)
        side(txt, atoms, 0.7)
        self.play(FadeIn(txt[:4]))
        self.next_slide(notes="Locality is the key assumption: an atom's energy depends only on its neighbourhood.")
        self.play(FadeIn(txt[4:]))
        self.next_slide(notes="Same message-passing machinery as last lecture, but the output is an energy per atom, "
                              "summed. Cost is linear in the number of atoms.")


class L27_S5_Data(Base):
    def construct(self):
        hd = header("Training data: energies AND forces")
        self.play(FadeIn(hd))
        boxes, arrows = flow(["DFT on many\nconfigurations", "energy, forces,\nstress", "fit network:\nloss on all three"],
                             3.0, 1.2, 22, 0.5)
        under(boxes, hd, 0.7); keep_in(boxes)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, color=GREY, stroke_width=4)
                          for i in range(2)])
        self.play(FadeIn(boxes), *[GrowArrow(a) for a in arrows])
        self.next_slide(notes="Configurations come from DFT relaxations and short MD runs: near-equilibrium and "
                              "somewhat distorted structures.")
        b = bullets(["One 100-atom structure: 1 energy + 300 force numbers",
                     "Forces make each DFT run worth far more",
                     "It only knows what it saw: train near your use"], 24)
        b.next_to(boxes, DOWN, buff=0.7).align_to(boxes, LEFT)
        keep_in(b)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="Typical accuracy targets: a few meV per atom in energy, tens of meV per Å in force.")


class L27_S6_EV(Base):
    def construct(self):
        hd = header("A property from the potential: bulk modulus")
        self.play(FadeIn(hd))
        V0, Bc = 16, 0.038
        E = lambda v: -5.0 + 0.5 * Bc * (v - V0) ** 2 + 0.002 * (v - V0) ** 3
        ax, deco = axes([12.5, 19.5, 1], [-5.02, -4.7, 0.1], "volume per atom (Å³)", "energy (eV/atom)", 5.0, 3.8,
                        xnum=[13, 16, 19], ynum=[-5.0, -4.8])
        plot_left(ax, deco, -2.4, -0.7)
        self.play(Create(ax), FadeIn(deco), Create(curve(ax, E, 12.8, 19.2, BLUE)))
        dots = VGroup(*[Dot(ax.c2p(v, E(v)), radius=0.09, color=ORANGE) for v in (15, 16, 17)])
        self.play(FadeIn(dots))
        calc = lines(["V0 = 16 Å³", "E(15) = -4.983", "E(16) = -5.000", "E(17) = -4.979", "",
                      "curvature ≈ 0.038", "B = V0 × curvature", "= 0.61 eV/Å³", "≈ 97 GPa"], 22)
        calc[8].set_color(GREEN)
        side(calc, ax, 0.5)
        self.play(FadeIn(calc[:4]))
        self.next_slide(notes="Scale the crystal, compute the energy at each volume with the potential, find the "
                              "minimum. Takes seconds instead of a DFT afternoon.")
        self.play(FadeIn(calc[4:]))
        self.next_slide(notes="Curvature = [E(15) + E(17) - 2E(16)] / 1 = (-4.983 - 4.979 + 10.000) = 0.038 eV/Å⁶. "
                              "B = 16 × 0.038 = 0.61 eV/Å³ × 160.2 = 97 GPa. The worksheet uses a different curve. "
                              "Professionally: fit a Birch-Murnaghan equation of state.")


class L27_S7_Wrap(Base):
    def construct(self):
        self.wrap(["ML potentials learn E(positions) from DFT, run fast",
                   "Energy = sum of local atom energies; force = -slope",
                   "Train on energies and forces near where you will use it"],
                  "energy-volume curve, forces and cost", "universal potentials in practice")


# =============================== Lecture 28 ===============================
class L28_S1_Title(Base):
    def construct(self):
        self.title("Universal Potentials", "in Practice", 28, 15,
                   "One potential for (almost) the whole periodic table. Useful, and easy to over-trust.")


class L28_S2_Universal(Base):
    def construct(self):
        hd = header("Trained on the Materials Project")
        self.play(FadeIn(hd))
        tb = table([["model", "year", "notes"],
                    ["M3GNet", "2022", "first widely used universal model"],
                    ["CHGNet", "2023", "also predicts magnetic moments"],
                    ["MACE-MP-0", "2023", "foundation model, easy to fine-tune"]], [2.6, 1.4, 5.6], 0.66, 22)
        under(tb, hd, 0.6); keep_in(tb)
        self.play(FadeIn(tb))
        self.next_slide(notes="All three are graph networks of the kind from lecture 26, trained to give energies, "
                              "forces and stresses.")
        b = bullets(["Data: MP relaxation trajectories (MPtrj),", "about 1.6 million structures, 89 elements",
                     "Learned PBE, so they inherit PBE's habits"], 24)
        b[1][0].set_opacity(0)
        b.next_to(tb, DOWN, buff=0.6).align_to(tb, LEFT)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="MPtrj: about 1.58 million structures from roughly 146,000 materials (Deng et al. 2023). "
                              "The potential's best possible answer is the PBE answer, including PBE's slight "
                              "overestimate of lattice constants.")


class L28_S3_Code(Base):
    def construct(self):
        hd = header("Relax a crystal in six lines")
        self.play(FadeIn(hd))
        src = ("from ase.build import bulk\n"
               "from ase.optimize import BFGS\n"
               "from ase.filters import FrechetCellFilter\n"
               "from mace.calculators import mace_mp\n"
               "\n"
               "atoms = bulk(\"Si\", \"diamond\", a=5.30)   # start too small\n"
               "atoms.calc = mace_mp(model=\"medium\")\n"
               "BFGS(FrechetCellFilter(atoms)).run(fmax=0.05)\n"
               "print(atoms.cell.lengths())")
        cb = code(src, 20)
        under(cb, hd, 0.5); keep_in(cb)
        self.play(FadeIn(cb[0]), FadeIn(cb[1][:5]))
        self.next_slide(notes="ASE (Atomic Simulation Environment) is the glue. The calculator can be DFT or an ML "
                              "potential; the rest of the script does not change.")
        self.play(FadeIn(cb[1][5:]))
        hl = SurroundingRectangle(cb[1][7], color=ORANGE, buff=0.06)
        self.play(Create(hl))
        note = card("Runs on a laptop CPU in seconds.\nSame job in DFT: hours on a cluster.", 7.6, 1.2, fill=PALE,
                    stroke=ORANGE, size=24).next_to(cb, DOWN, buff=0.4)
        self.play(FadeIn(note))
        self.next_slide(notes="The demo notebook runs this in Colab. The filter lets the cell shape relax as well "
                              "as the atoms. Expect a close to 5.47 Å (the PBE value).")


class L28_S4_Relax(Base):
    def construct(self):
        hd = header("What a relaxation does")
        self.play(FadeIn(hd))
        boxes, arrows = flow(["energy + forces\n(+ stress)", "move atoms\ndownhill", "all forces\n< 0.05 eV/Å?"],
                             2.9, 1.2, 22, 0.6)
        boxes.move_to([0, 1.1, 0]); keep_in(boxes)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, color=GREY, stroke_width=4)
                          for i in range(2)])
        back = Arrow(boxes[2].get_bottom(), boxes[0].get_bottom(), buff=0.1, color=ORANGE, stroke_width=4,
                     path_arc=-1.2)
        no = T("no: repeat", 22, ORANGE).next_to(back, DOWN, buff=0.1)
        yes = T("yes: done", 22, GREEN).next_to(boxes[2], UP, buff=0.2)
        self.play(FadeIn(boxes), *[GrowArrow(a) for a in arrows])
        self.play(Create(back), FadeIn(no), FadeIn(yes))
        self.next_slide(notes="It is gradient descent again, on atom positions instead of model weights. The optimiser "
                              "(BFGS, FIRE) chooses the step.")
        tb = table([["step", "max force (eV/Å)"], ["0", "1.20"], ["5", "0.31"], ["10", "0.08"], ["13", "0.04 ✓"]],
                   [1.4, 3.2], 0.5, 22)
        tb.move_to([0, -2.75, 0])
        self.play(FadeIn(tb))
        self.next_slide(notes="Illustrative log. A loose fmax (0.1) is fine for screening; tighten it for final numbers.")


class L28_S5_Soft(Base):
    def construct(self):
        hd = header("Known weakness: too soft")
        self.play(FadeIn(hd))
        ax, deco = axes([-1, 1, 0.5], [0, 1.2, 0.5], "displacement from equilibrium", "energy", 5.0, 3.6)
        plot_left(ax, deco, -2.4, -0.7)
        c1 = curve(ax, lambda x: 1.1 * x * x, -1, 1, BLUE)
        c2 = curve(ax, lambda x: 0.75 * x * x, -1, 1, ORANGE)
        self.play(Create(ax), FadeIn(deco), Create(c1))
        self.play(FadeIn(T("DFT", 22, BLUE).next_to(ax.c2p(-1, 1.1), RIGHT, buff=0.15)))
        self.play(Create(c2))
        self.play(FadeIn(T("universal ML", 22, ORANGE).move_to(ax.c2p(0.5, 0.95))))
        txt = lines(["Flatter curve →", "too low:", "- phonon frequencies", "- elastic moduli",
                     "- migration barriers", "", "Fix: fine-tune on", "a few hundred DFT", "runs of your system"], 22)
        txt[6].set_color(GREEN)
        side(txt, ax, 0.5)
        self.play(FadeIn(txt))
        self.next_slide(notes="Training data is mostly near-equilibrium relaxation snapshots, so the model rarely sees "
                              "strongly pushed atoms and underestimates curvature. Systematic softening is reported for "
                              "MACE-MP-0, CHGNet and M3GNet (Deng et al. 2024).")


class L28_S6_Discovery(Base):
    def construct(self):
        hd = header("Small errors, big consequences")
        self.play(FadeIn(hd))
        ax, deco = axes([-0.15, 0.15, 0.05], [0, 1, 0.5], "energy above hull (eV/atom)", "materials", 6.0, 3.0,
                        xnum=[-0.1, 0, 0.1])
        g = VGroup(ax, deco).move_to([0, 0.15, 0])
        bell = curve(ax, lambda x: 0.9 * math.exp(-(x / 0.05) ** 2), -0.15, 0.15, BLUE)
        band = Polygon(ax.c2p(-0.03, 0), ax.c2p(0.03, 0), ax.c2p(0.03, 1), ax.c2p(-0.03, 1),
                       fill_color=RED, fill_opacity=0.18, stroke_width=0)
        zero = DashedLine(ax.c2p(0, 0), ax.c2p(0, 1), color=INK, stroke_width=3)
        self.play(Create(ax), FadeIn(deco), Create(bell), Create(zero))
        self.ask("Left of zero is stable. The model is off by 30 meV/atom.\nWhich materials could get the wrong label?", -2.95,
                 notes="The ones close to the dashed line, and that is where most of them are.")
        self.play(FadeIn(band))
        lab = T("± 30 meV/atom model error", 22, RED).next_to(ax.c2p(0, 1), UP, buff=0.1)
        self.play(FadeIn(lab))
        self.next_slide(notes="Many candidate materials sit within a few tens of meV of the hull. An error of 30 meV "
                              "flips stable to unstable for all of them.")
        b = bullets(["Matbench Discovery ranks potentials on stable/unstable: F1, precision", "A low energy MAE is not enough (Bartel et al. 2020)",
                     "Anything within the error band: verify with DFT"], 22)
        b.move_to([0, -2.95, 0]); keep_in(b)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="Callback to lecture 12 (precision and recall) and week 3's Bartel paper on formation "
                              "energy vs stability.")


class L28_S7_Funnel(Base):
    def construct(self):
        hd = header("How to use them: a funnel")
        self.play(FadeIn(hd))
        stages = [("100,000 candidates", "ML potential: relax, rank", 9.0, LIGHT),
                  ("500", "DFT: verify the best", 6.6, PALE),
                  ("10", "experiment", 4.2, "#E8F5E9")]
        prev = hd
        cards = VGroup()
        for n, what, w, f in stages:
            c = card(n + "\n" + what, w, 1.2, fill=f, size=24)
            c.next_to(prev, DOWN, buff=0.45).set_x(0)
            cards.add(c)
            self.play(FadeIn(c))
            prev = c
        self.next_slide(notes="ML potentials are screening tools. Trust them to rank and to throw out the obvious "
                              "losers; check the winners with DFT; make the last few.")
        msg = T("Trust to rank. Verify to claim.", 30, ORANGE, "BOLD").next_to(cards, DOWN, buff=0.5)
        self.play(Write(msg))
        self.next_slide(notes="This is the habit to leave them with.")


class L28_S8_Wrap(Base):
    def construct(self):
        self.wrap(["Universal potentials learned PBE for 89 elements",
                   "Fast relaxations with ASE; watch for softening",
                   "Use them to rank and screen; verify claims with DFT"],
                  "trust, verify or reject four results", "inverse design and generative models")
