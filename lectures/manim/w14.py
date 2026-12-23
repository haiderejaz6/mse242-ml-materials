"""MSE-242 Week 14 decks: Lecture 25 (CNNs), Lecture 26 (graph networks for crystals)."""
from mse242 import *
from manim import SurroundingRectangle, ReplacementTransform, Indicate, Rotate, DashedVMobject
from w11 import micro, im


def grid_cells(vals, s=0.55, size=20, cmap=None):
    g = VGroup()
    n, m = vals.shape
    for i in range(n):
        for j in range(m):
            v = vals[i, j]
            fill = cmap(v) if cmap else "#FFFFFF"
            sq = Square(s, stroke_color="#9AA6BD", stroke_width=2, fill_color=fill, fill_opacity=1)
            sq.move_to([j * s, -i * s, 0])
            col = "#FFFFFF" if fill == "#3A3A3A" else INK
            g.add(VGroup(sq, T(f"{v:g}", size, col).move_to(sq)))
    return g


# =============================== Lecture 25 ===============================
class L25_S1_Title(Base):
    def construct(self):
        self.title("Convolutional", "Networks", 25, 14,
                   "Images again, but now the network learns its own filters instead of us choosing a threshold.")


class L25_S2_Why(Base):
    def construct(self):
        hd = header("Why not feed pixels into an MLP?")
        self.play(FadeIn(hd))
        img, _ = micro(64, 7)
        m = im(img, 3.0).move_to([-3.6, 0.3, 0])
        self.play(FadeIn(m))
        cap = T("200 × 200 pixels", 22, GREY).next_to(m, DOWN, buff=0.2)
        self.play(FadeIn(cap))
        b = bullets(["40,000 inputs → 40,000 weights", "per hidden neuron",
                     "Shift the image 1 pixel: totally", "different input vector",
                     "Neighbouring pixels are treated", "as unrelated"], 24)
        for i in (1, 3, 5):
            b[i][0].set_opacity(0)
        side(b, m, 0.6)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.2))
        self.next_slide(notes="An MLP throws away the fact that pixels sit next to each other.")
        msg = card("Idea: one small filter, slid everywhere.\nSame weights at every position.", FW - 1.2, 1.2,
                   fill=PALE, stroke=ORANGE, size=26).move_to([0, -2.9, 0])
        self.play(FadeIn(msg))
        self.next_slide(notes="Weight sharing: a 3 x 3 filter has 9 weights whatever the image size. And a crack looks "
                              "like a crack wherever it is in the image.")


class L25_S3_Conv(Base):
    def construct(self):
        hd = header("Convolution: multiply, add, slide")
        self.play(FadeIn(hd))
        img = np.array([[0, 0, 1, 1, 1]] * 5)
        filt = np.array([[-1, 0, 1]] * 3)
        cm = lambda v: "#3A3A3A" if v == 0 else "#F2F2F2"
        G = grid_cells(img, 0.62, 22, cm).move_to([-3.0, -0.5, 0])
        F = grid_cells(filt, 0.55, 20, lambda v: {-1: "#F8D7D7", 0: "#FFFFFF", 1: "#D7EAD8"}[v]).move_to([0.2, 1.2, 0])
        lt = T("image", 22, GREY).next_to(G, UP, buff=0.2)
        lf = T("filter", 22, GREY).next_to(F, UP, buff=0.2)
        self.play(FadeIn(G), FadeIn(lt), FadeIn(F), FadeIn(lf))
        self.next_slide(notes="Dark on the left, bright on the right: a vertical edge. The worksheet does a horizontal "
                              "edge, so this does not give the answer away.")
        self.ask("Put the filter on the top-left 3 × 3 block:\nmultiply pair by pair and add. What do you get?", -3.1,
                 notes="One minute. Then slide the filter with them.")
        out = np.zeros((3, 3))
        for i in range(3):
            for j in range(3):
                out[i, j] = (img[i:i + 3, j:j + 3] * filt).sum()
        O = grid_cells(out, 0.62, 22).move_to([3.4, -0.5, 0])
        lo = T("output", 22, GREY).next_to(O, UP, buff=0.2)
        self.play(FadeIn(VGroup(*[c[0] for c in O])), FadeIn(lo))
        win = Square(0.62 * 3, color=ORANGE, stroke_width=6)
        s = 0.62
        first = True
        for i in range(3):
            for j in range(3):
                centre = G[(i + 1) * 5 + (j + 1)][0].get_center()
                if first:
                    win.move_to(centre)
                    self.play(Create(win))
                else:
                    self.play(win.animate.move_to(centre), run_time=0.35)
                if first:
                    calc = T("0·(-1)+0·0+1·1 per row × 3 = 3", 20, ORANGE).move_to([0, -3.3, 0])
                    self.play(FadeIn(calc))
                self.play(FadeIn(O[i * 3 + j][1]), run_time=0.25)
                if first:
                    self.next_slide(notes="Top-left window: columns 1-3 are 0, 0, 1. Each row gives "
                                          "0×(-1) + 0×0 + 1×1 = 1; three rows give 3.")
                    first = False
        self.next_slide(notes="Large output where the window straddles the edge, zero in the flat bright region. "
                              "The filter is an edge detector. A CNN learns these numbers by backprop.")
        size = T("output size = (5 - 3) / 1 + 1 = 3", 22, BLUE).move_to([0, -3.3, 0])
        self.play(ReplacementTransform(calc, size))
        self.next_slide(notes="Output size = (input - filter) / stride + 1. No padding here.")


class L25_S4_Stack(Base):
    def construct(self):
        hd = header("A CNN: conv, ReLU, pool, repeat")
        self.play(FadeIn(hd))
        labels = ["image\n64×64", "conv 3×3\n16 filters", "pool 2×2", "conv 3×3\n32 filters", "pool 2×2",
                  "dense\n6 classes"]
        boxes, arrows = flow(labels, 1.55, 1.2, 20, 0.22,
                             fills=[LIGHT, PALE, "#E8F5E9", PALE, "#E8F5E9", LIGHT])
        boxes.move_to([0, 1.0, 0]); keep_in(boxes)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.03, color=GREY,
                                stroke_width=3, max_tip_length_to_length_ratio=0.4) for i in range(5)])
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.2), *[GrowArrow(a) for a in arrows])
        self.ask("Start with 64 × 64 pixels, no padding.\nWhat size reaches the dense layer?", -2.0,
                 notes="Conv layers find patterns, ReLU adds the kink, pooling keeps the strongest response in each 2 x 2 block and "
                       "halves the size. Let them work along the row.")
        sizes = ["64", "62", "31", "29", "14", "6"]
        st = VGroup(*[T(s if k < 5 else "6", 22, BLUE, "BOLD").next_to(boxes[k], DOWN, buff=0.25)
                      for k, s in enumerate(sizes)])
        self.play(LaggedStart(*[FadeIn(x) for x in st], lag_ratio=0.2))
        note = lines(["Images shrink, channels grow: 64×64×1 → 14×14×32.",
                      "Early filters: edges and spots. Later: textures, shapes.",
                      "Pooling: 2×2 max, so a small shift barely matters.",
                      "Softmax at the end: six scores → six probabilities, sum 1."], 24)
        note.move_to([0, -2.2, 0]); keep_in(note)
        self.play(FadeIn(note))
        self.next_slide(notes="(64 - 3) + 1 = 62; pool to 31; (31 - 3) + 1 = 29; pool to 14 (floor). "
                              "The dense layer at the end is an ordinary MLP on the learned features.")


class L25_S4b_UNet(Base):
    def construct(self):
        hd = header("A label for every pixel: U-Net")
        self.play(FadeIn(hd))
        img, lab = micro(64, 7)
        a = im(img, 1.9).move_to([-4.1, 1.0, 0])
        b = im(np.where(lab == lab.max(), 235, 40).astype(np.uint8), 1.9).move_to([4.1, 1.0, 0])
        self.play(FadeIn(a), FadeIn(T("micrograph", 20, GREY).next_to(a, DOWN, buff=0.12)))
        self.ask("The last network gives one label per image. A phase fraction\nneeds one label per pixel. What must change?", -2.3,
                 notes="Pooling threw the positions away. We need a way back up to full size.")
        down = [(-2.4, 2.0), (-1.5, 1.3), (-0.75, 0.7)]
        blocks = VGroup(*[Rectangle(width=0.45, height=h, fill_color=BLUE, fill_opacity=0.7, stroke_width=0).move_to([x, 1.0, 0]) for x, h in down],
                        Rectangle(width=0.45, height=0.4, fill_color=GREY, fill_opacity=0.8, stroke_width=0).move_to([0, 1.0, 0]),
                        *[Rectangle(width=0.45, height=h, fill_color=GREEN, fill_opacity=0.7, stroke_width=0).move_to([-x, 1.0, 0]) for x, h in down[::-1]])
        self.play(LaggedStart(*[FadeIn(k) for k in blocks], lag_ratio=0.15))
        skips = VGroup(*[Arrow(blocks[i].get_top(), blocks[6 - i].get_top(), path_arc=-0.9, color=ORANGE, stroke_width=4, buff=0.05,
                               max_tip_length_to_length_ratio=0.08) for i in (0, 1)])
        self.play(Create(skips))
        self.play(FadeIn(b), FadeIn(T("phase map", 20, GREY).next_to(b, DOWN, buff=0.12)))
        txt = lines(["blue: shrink, find WHAT is there", "green: grow back to full size, say WHERE", "orange: copy the fine detail across",
                     "needs hand-labelled images, but only tens of them"], 26)
        for t, c in zip(txt, (BLUE, GREEN, ORANGE, INK)):
            t.set_color(c)
        txt.move_to([0, -2.2, 0])
        self.play(FadeIn(txt))
        self.next_slide(notes="This is the supervised segmentation promised in lecture 20. It handles texture and uneven light, where "
                              "clustering on brightness fails. U-Net: Ronneberger et al. 2015, first trained on about 30 microscope "
                              "images with heavy augmentation. The picture shows the target phase map, not a trained result.")


class L25_S5_Transfer(Base):
    def construct(self):
        hd = header("Transfer learning: borrow a trained network")
        self.play(FadeIn(hd))
        blocks = VGroup(*[Rectangle(width=0.9, height=2.6 - 0.25 * k, fill_color=BLUE, fill_opacity=0.25 + 0.1 * k,
                                    stroke_color=BLUE, stroke_width=2) for k in range(6)])
        blocks.arrange(RIGHT, buff=0.15).move_to([-1.2, 0.4, 0])
        head = Rectangle(width=0.9, height=1.0, fill_color=GREY, fill_opacity=0.6, stroke_color=GREY).next_to(blocks, RIGHT, buff=0.3)
        hl = T("1,000\nphoto classes".split("\n")[0], 20, GREY).next_to(head, DOWN, buff=0.15)
        hl2 = T("photo classes", 20, GREY).next_to(hl, DOWN, buff=0.05)
        cap = T("ResNet-18, trained on 1.2 million everyday photos", 22, GREY).next_to(blocks, UP, buff=0.4)
        cap.set_x(0)
        self.play(FadeIn(blocks), FadeIn(head), FadeIn(hl), FadeIn(hl2), FadeIn(cap))
        self.next_slide(notes="Someone else spent weeks of GPU time training this. The early layers learned generic "
                              "edges and textures.")
        new = Rectangle(width=0.9, height=1.0, fill_color=ORANGE, fill_opacity=0.8, stroke_color=ORANGE).move_to(head)
        nl = T("6 defect", 20, ORANGE).move_to(hl)
        nl2 = T("classes", 20, ORANGE).move_to(hl2)
        self.play(ReplacementTransform(head, new), ReplacementTransform(hl, nl), ReplacementTransform(hl2, nl2))
        fz = T("keep (frozen or small lr)", 22, BLUE).next_to(blocks, DOWN, buff=0.3)
        self.play(FadeIn(fz))
        self.next_slide(notes="Replace only the last layer with 6 outputs for the NEU steel-surface defect classes. "
                              "Train it, then optionally unfreeze the rest with a small learning rate.")
        b = bullets(["1,800 labelled steel images are enough", "Augment: flips, rotations, small crops",
                     "Typical NEU accuracy: well above 90%"], 24)
        b.move_to([0, -2.7, 0]); keep_in(b)
        self.play(LaggedStart(*[FadeIn(x) for x in b], lag_ratio=0.3))
        self.next_slide(notes="Training a CNN from scratch on 1,800 images would overfit badly. Transfer learning is "
                              "the default for small materials image datasets.")


class L25_S6_Augment(Base):
    def construct(self):
        hd = header("Augmentation: free extra data")
        self.play(FadeIn(hd))
        img, _ = micro(64, 11)
        vs = [img, img[:, ::-1], img[::-1, :], np.rot90(img), np.clip(img.astype(int) + 40, 0, 255).astype(np.uint8)]
        names = ["original", "mirror", "flip", "rotate 90°", "brighter"]
        row = Group(*[im(v, 1.7) for v in vs]).arrange(RIGHT, buff=0.25).move_to([0, 0.6, 0])
        labs = VGroup(*[T(n, 20, GREY).next_to(row[k], DOWN, buff=0.15) for k, n in enumerate(names)])
        self.play(FadeIn(row[0]), FadeIn(labs[0]))
        self.play(LaggedStart(*[FadeIn(row[k]) for k in range(1, 5)], lag_ratio=0.2), FadeIn(labs[1:]))
        self.next_slide(notes="The label does not change when you flip a micrograph, so each image becomes many.")
        warn = card("Only use changes that keep the label true.\nDo not augment the test set.", FW - 1.2, 1.2,
                    fill=PALE, stroke=ORANGE, size=26).move_to([0, -2.4, 0])
        self.play(FadeIn(warn))
        self.next_slide(notes="Rotating a textured steel surface is fine. Rotating an image where direction matters "
                              "(rolling direction, a gradient) changes the physics. Augment training data only.")


class L25_S7_Wrap(Base):
    def construct(self):
        self.wrap(["A filter slides over the image: multiply, add, slide",
                   "Conv, ReLU, pool, repeat; dense layer at the end",
                   "Small datasets: transfer learning + augmentation"],
                  "convolve by hand, sizes, and a defect confusion matrix", "graph networks for crystals")


# =============================== Lecture 26 ===============================
from manim import Group  # noqa: E402


class L26_S1_Title(Base):
    def construct(self):
        self.title("Graph Networks", "for Crystals", 26, 14,
                   "Images have pixels on a grid. Crystals have atoms and bonds. Graph networks are CNNs for that.")


class L26_S2_Same(Base):
    def construct(self):
        hd = header("Same formula, different material")
        self.play(FadeIn(hd))
        tb = table([["", "rutile TiO₂", "anatase TiO₂"],
                    ["formula", "TiO₂", "TiO₂"],
                    ["Magpie features", "identical", "identical"],
                    ["structure", "tetragonal, P4₂/mnm", "tetragonal, I4₁/amd"],
                    ["band gap (expt)", "≈ 3.0 eV", "≈ 3.2 eV"],
                    ["density (g/cm³)", "4.25", "3.89"]], [3.0, 3.2, 3.2], 0.65, 22,
                   fills={(2, 1): "#F8D7D7", (2, 2): "#F8D7D7"})
        under(tb, hd, 0.6); keep_in(tb)
        for i, r in enumerate(tb):
            if i == 2:
                self.ask("Same formula. What will a week 3 model predict\nfor their two band gaps?", -2.4,
                         notes="The same number for both, because the inputs are the same.")
            self.play(FadeIn(r), run_time=0.4)
        self.next_slide(notes="Composition models from week 3 give both polymorphs the same prediction. They cannot "
                              "be right for both.")
        msg = card("To tell them apart, the model must see the structure:\nwhich atoms touch, and how far apart.",
                   FW - 1.2, 1.2, fill=PALE, stroke=ORANGE, size=24).next_to(tb, DOWN, buff=0.5)
        self.play(FadeIn(msg))
        self.next_slide(notes="Same story for diamond vs graphite, alpha vs gamma iron, and every polymorph pair.")


class L26_S3_Graph(Base):
    def construct(self):
        hd = header("A crystal as a graph")
        self.play(FadeIn(hd))
        pos = []
        atoms = VGroup()
        for i in range(4):
            for j in range(4):
                big = (i + j) % 2 == 0
                c = Circle(radius=0.32 if big else 0.22, color=BLUE if big else ORANGE,
                           fill_color=BLUE if big else ORANGE, fill_opacity=1)
                c.move_to([-4.6 + 1.0 * j + 0.5 * (i % 2) * 0, 1.3 - 1.0 * i, 0])
                atoms.add(c)
        self.play(FadeIn(atoms))
        lab = T("rock-salt layer (Na, Cl)", 22, GREY).next_to(atoms, DOWN, buff=0.3)
        self.play(FadeIn(lab))
        self.next_slide(notes="A 2D slice of rock salt. Real crystals are 3D and periodic, but the idea is the same.")
        centre = atoms[5]
        rc = Circle(radius=1.15, color=RED, stroke_width=3).move_to(centre)
        self.play(Create(DashedVMobject(rc, num_dashes=30)))
        bonds = VGroup(*[Line(centre.get_center(), atoms[k].get_center(), color=RED, stroke_width=5)
                         for k in (1, 4, 6, 9)])
        bonds.set_z_index(-1)
        self.play(Create(bonds))
        self.next_slide(notes="Pick a cutoff radius. Every neighbour inside it gets an edge.")
        info = lines(["node = atom", "  features: element,", "  electronegativity,", "  radius ...", "",
                      "edge = neighbour pair", "  features: distance", "", "periodic: edges wrap", "around the cell"], 24)
        for k in (0, 5):
            info[k].set_color(BLUE)
        info[8].set_color(ORANGE)
        info.move_to([2.6, -0.2, 0]); keep_in(info)
        self.play(FadeIn(info))
        self.next_slide(notes="Distances are usually expanded into many numbers (Gaussian basis) so the network can "
                              "learn sharp distance effects. pymatgen finds the neighbours for you.")


class L26_S4_Message(Base):
    def construct(self):
        hd = header("Message passing: listen to your neighbours")
        self.play(FadeIn(hd))
        c = neuron("1", BLUE, 0.45, 26).move_to([-2.6, -0.4, 0])
        nb = VGroup(*[neuron(v, ORANGE, 0.38, 24).move_to(c.get_center() + 1.9 * np.array([math.cos(a), math.sin(a), 0]))
                      for v, a in [("3", 1.9), ("5", -0.2), ("4", -2.4)]])
        ed = VGroup(*[Line(c.get_center(), n.get_center(), color="#9AA6BD", stroke_width=4).set_z_index(-1) for n in nb])
        self.play(FadeIn(c), FadeIn(nb), Create(ed))
        self.next_slide(notes="One atom with feature 1 and three neighbours. Real features are vectors of 64 numbers.")
        msgs = VGroup(*[Arrow(n.get_center(), c.get_center(), buff=0.48, color=ORANGE, stroke_width=6) for n in nb])
        self.play(*[GrowArrow(m) for m in msgs])
        calc = lines(["1. collect: mean(3, 5, 4) = 4", "2. transform: × learned weight", "    (say 0.5) → 2",
                      "3. update: 1 + 2 = 3"], 24)
        calc.move_to([2.6, 0.2, 0]); keep_in(calc)
        self.ask("New value = own value\n+ 0.5 × mean of the neighbours.\nWhat is it?", 0.2, 2.6, 4.8, notes="Half a minute.")
        self.play(FadeIn(calc[0]))
        self.play(FadeIn(calc[1:3]))
        new = neuron("3", GREEN, 0.45, 26).move_to(c)
        self.play(FadeIn(calc[3]), ReplacementTransform(c, new))
        self.next_slide(notes="h_new = h + W × mean(neighbours). Every atom does this at the same time. "
                              "The worksheet uses the plain rule without W, and students find out why W matters.")
        rep = card("Repeat 3 to 4 times: each atom now knows\nits neighbours' neighbours' neighbours.", FW - 1.2, 1.2,
                   fill=PALE, stroke=ORANGE, size=24).move_to([0, -2.9, 0])
        self.play(FadeIn(rep))
        self.next_slide(notes="Like stacking conv layers: each round widens what each atom sees.")


class L26_S5_Readout(Base):
    def construct(self):
        hd = header("From atoms to one prediction")
        self.play(FadeIn(hd))
        boxes, arrows = flow(["crystal\nstructure", "graph\n(cutoff)", "message\npassing ×3",
                              "average over\natoms", "MLP →\nproperty"], 1.85, 1.2, 20, 0.25,
                             fills=[LIGHT, LIGHT, PALE, "#E8F5E9", LIGHT])
        boxes.move_to([0, 1.0, 0]); keep_in(boxes)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.03, color=GREY,
                                stroke_width=3, max_tip_length_to_length_ratio=0.4) for i in range(4)])
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.2), *[GrowArrow(a) for a in arrows])
        self.next_slide(notes="Averaging over atoms means the answer does not depend on how many atoms are in the cell "
                              "you chose.")
        tb = table([["model", "year", "idea"],
                    ["CGCNN", "2018", "first crystal graph CNN"],
                    ["MEGNet", "2019", "adds a global state (T, P)"],
                    ["ALIGNN", "2021", "adds bond angles"]], [2.2, 1.4, 5.0], 0.6, 22)
        tb.move_to([0, -1.9, 0]); keep_in(tb)
        self.play(FadeIn(tb))
        self.next_slide(notes="These top the matbench leaderboards for structure-based tasks such as formation energy "
                              "with tens of thousands of structures. With a few hundred rows, a forest on composition "
                              "is still competitive.")


class L26_S6_Invariant(Base):
    def construct(self):
        hd = header("The graph does not care how you write it down")
        self.play(FadeIn(hd))
        tri = VGroup(neuron("Ti", BLUE, 0.36, 20).move_to([-0.9, 0.4, 0]),
                     neuron("O", ORANGE, 0.3, 20).move_to([0.6, 1.1, 0]),
                     neuron("O", ORANGE, 0.3, 20).move_to([0.4, -0.5, 0]))
        e = VGroup(Line(tri[0].get_center(), tri[1].get_center(), color="#9AA6BD", stroke_width=4),
                   Line(tri[0].get_center(), tri[2].get_center(), color="#9AA6BD", stroke_width=4)).set_z_index(-1)
        g = VGroup(e, tri).move_to([-3.2, 0.2, 0])
        self.play(FadeIn(g))
        g2 = g.copy()
        self.play(g2.animate.rotate(1.2).shift(RIGHT * 3.4 + DOWN * 0.2))
        txt = bullets(["Rotate it: same graph", "Shift it: same graph", "Renumber the atoms: same graph",
                       "A coordinate list changes every time"], 24)
        txt[3][1].set_color(RED)
        txt.move_to([0, -2.4, 0]); keep_in(txt)
        self.play(LaggedStart(*[FadeIn(x) for x in txt], lag_ratio=0.3))
        self.next_slide(notes="Physics does not change when you rotate a crystal or relabel atoms, so the model "
                              "should not either. Graphs build that in. Next week: the same idea predicts energies "
                              "and forces.")


class L26_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Composition cannot tell polymorphs apart; structure can",
                   "Atoms = nodes, neighbours within a cutoff = edges",
                   "Message passing, then average over atoms, then predict"],
                  "build a crystal graph and pass one message", "from DFT to machine-learned potentials")
