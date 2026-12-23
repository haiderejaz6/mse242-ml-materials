"""MSE-242 Week 13 decks: Lecture 23 (training dynamics), Lecture 24 (regularising and retraining)."""
from mse242 import *
from manim import Ellipse, SurroundingRectangle, ReplacementTransform, Cross, Indicate


# =============================== Lecture 23 ===============================
class L23_S1_Title(Base):
    def construct(self):
        self.title("Training Dynamics", "", 23, 13,
                   "Same five-line loop as last time. Today: the knobs that decide whether it works.")


class L23_S2_Rate(Base):
    def construct(self):
        hd = header("The learning rate decides everything")
        self.play(FadeIn(hd))
        f = lambda w: 0.5 * (w - 2) ** 2
        specs = [("too small", 0.08, GREY), ("about right", 0.7, GREEN), ("too big", 2.1, RED)]
        groups = []
        for k, (name, lr, col) in enumerate(specs):
            ax, deco = axes([-1, 5, 1], [0, 5, 1], "w", "loss", 3.0, 2.6)
            g = VGroup(ax, deco).move_to([-3.6 + 3.6 * k, 0.3, 0])
            c = curve(ax, f, -1, 5, BLUE, 50, 4)
            rate = T(f"rate {lr}", 24, col, "BOLD").next_to(g, UP, buff=0.15)
            lab = T(name, 24, col, "BOLD").next_to(g, DOWN, buff=0.2)
            groups.append((ax, g, c, lab, lr, col, rate))
        for ax, g, c, lab, lr, col, rate in groups:
            self.play(Create(ax), FadeIn(g[1]), Create(c), FadeIn(rate), run_time=0.8)
        self.ask("Same bowl, three learning rates.\nWhat will each ball do in six steps?", -3.0,
                 notes="Same loss bowl three times. Only the step size changes.")
        for ax, g, c, lab, lr, col, rate in groups:
            w = 1.2 if lr > 2 else -0.6
            d = Dot(ax.c2p(w, min(f(w), 5)), radius=0.09, color=col)
            self.add(d)
            path = VGroup()
            for _ in range(6):
                w2 = w - lr * (w - 2)
                w2 = max(-1, min(5, w2))
                seg = Line(ax.c2p(w, min(f(w), 5)), ax.c2p(w2, min(f(w2), 5)), color=col, stroke_width=3)
                path.add(seg)
                self.play(Create(seg), d.animate.move_to(ax.c2p(w2, min(f(w2), 5))), run_time=0.25)
                w = w2
            self.play(FadeIn(lab), run_time=0.4)
        msg = card("Too small: crawls.  Right: settles.\nToo big: bounces outwards and diverges (NaN).", FW - 1.2, 1.2,
                   fill=PALE, stroke=ORANGE, size=26).move_to([0, -3.0, 0])
        self.play(FadeIn(msg))
        self.next_slide(notes="With Adam, 1e-3 is a good first guess. Try a factor of 10 either side. "
                              "Loss = NaN almost always means the learning rate is too big or the inputs are unscaled.")


class L23_S3_Batches(Base):
    def construct(self):
        hd = header("Epochs, batches, steps")
        self.play(FadeIn(hd))
        rows = VGroup(*[Rectangle(width=0.36, height=0.36, stroke_color="#9AA6BD", stroke_width=1,
                                  fill_color=LIGHT, fill_opacity=1) for _ in range(40)])
        rows.arrange_in_grid(4, 10, buff=0.04).move_to([-2.4, 0.6, 0])
        lab = T("training set: 1,000 rows", 24).next_to(rows, UP, buff=0.25)
        self.play(FadeIn(rows), FadeIn(lab))
        self.next_slide(notes="Each little square stands for 25 rows.")
        cols = [ORANGE, GREEN, BLUE, RED]
        batches = VGroup()
        for b in range(4):
            sel = VGroup(*rows[b * 10:(b + 1) * 10])
            self.play(sel.animate.set_fill(cols[b], 0.8), run_time=0.4)
        txt = lines(["batch = 250 rows", "1 batch → 1 step", "4 steps = 1 epoch", "", "50 epochs", "= 200 steps"], 26)
        txt[1].set_color(ORANGE); txt[5].set_color(GREEN)
        side(txt, rows, 0.6)
        self.play(FadeIn(txt))
        self.next_slide(notes="An epoch is one pass through all the training data. A step uses one mini-batch. "
                              "Shuffle every epoch so batches differ.")
        tb = table([["batch size", "steps / epoch", "each step"],
                    ["small (32)", "many", "noisy, cheap"],
                    ["all rows", "one", "exact, slow, memory-hungry"]], [2.4, 2.4, 4.2], 0.6, 22)
        tb.move_to([0, -2.5, 0]); keep_in(tb)
        self.play(FadeIn(tb))
        self.next_slide(notes="Mini-batches of 32 to 256 are the usual compromise. A little noise even helps escape "
                              "flat spots.")


class L23_S4_Optim(Base):
    def construct(self):
        hd = header("SGD, momentum, Adam")
        self.play(FadeIn(hd))
        c0 = np.array([0.6, -0.6, 0])
        rings = VGroup(*[Ellipse(width=1.6 * k, height=0.55 * k, color="#9AA6BD", stroke_width=2).move_to(c0)
                         for k in [1, 2, 3, 4, 5]])
        self.play(Create(rings))
        target = Dot(c0, radius=0.1, color=INK)
        self.add(target)
        # SGD zig-zag
        pts = [c0 + np.array([-3.6, 1.2, 0])]
        for i in range(9):
            p = pts[-1]
            pts.append(c0 + np.array([(p - c0)[0] * 0.82, -(p - c0)[1] * 0.78, 0]))
        sgd = VGroup(*[Line(pts[i], pts[i + 1], color=ORANGE, stroke_width=4) for i in range(len(pts) - 1)])
        self.play(Create(sgd), run_time=2)
        l1 = T("plain SGD: zig-zags across the valley", 22, ORANGE).move_to([0, 2.0, 0])
        self.play(FadeIn(l1))
        self.next_slide(notes="The valley is steep across and gentle along. Plain gradient descent bounces across "
                              "the steep direction and crawls along the gentle one.")
        q = [c0 + np.array([-3.6, 1.2, 0]), c0 + np.array([-2.5, 0.35, 0]), c0 + np.array([-1.3, -0.15, 0]),
             c0 + np.array([-0.4, 0.05, 0]), c0 + np.array([0, 0, 0])]
        mom = VGroup(*[Line(q[i], q[i + 1], color=GREEN, stroke_width=5) for i in range(len(q) - 1)])
        self.play(Create(mom), run_time=1.5)
        l2 = T("momentum / Adam: averages past steps, rolls straight down", 22, GREEN).next_to(l1, DOWN, buff=0.15)
        self.play(FadeIn(l2))
        note = card("Adam also gives each weight its own step size.\nDefault choice: Adam, lr = 1e-3.", 8.4, 1.2,
                    fill=PALE, stroke=ORANGE, size=24).move_to([0, -3.1, 0])
        self.play(FadeIn(note))
        self.next_slide(notes="Momentum is like a heavy ball: the zig-zags cancel and the downhill part adds up. "
                              "Adam = momentum + per-weight scaling. That is why one learning rate works for most nets.")


class L23_S5_Read(Base):
    def construct(self):
        hd = header("How to read a pair of loss curves")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 100, 25], [0, 1.2, 0.5], "epoch", "loss", 5.0, 3.6, xnum=[0, 50, 100], ynum=[0, 1])
        plot_left(ax, deco, -2.6, -0.6)
        tr = lambda e: 0.2 + 0.8 * math.exp(-e / 15)
        va = lambda e: 0.3 + 0.8 * math.exp(-e / 15)
        self.play(Create(ax), FadeIn(deco), Create(curve(ax, tr, 0, 100, BLUE)), Create(curve(ax, va, 0, 100, ORANGE)))
        self.play(FadeIn(T("train", 20, BLUE).next_to(ax.c2p(100, tr(100)), DOWN, buff=0.1).shift(LEFT * 0.5)),
                  FadeIn(T("validation", 20, ORANGE).next_to(ax.c2p(100, va(100)), UP, buff=0.1).shift(LEFT * 0.8)))
        self.next_slide(notes="A healthy pair: both fall, both flatten, small steady gap.")
        qs = lines(["Ask three things:", "", "1. Level: are both high?", "2. Gap: is validation", "pulling away?",
                    "3. Shape: smooth, jagged,", "or still falling?"], 24)
        qs[0].set_color(BLUE)
        side(qs, ax, 0.5)
        self.play(FadeIn(qs))
        self.next_slide(notes="Level high = underfitting. Growing gap = overfitting. Jagged = learning rate too big. "
                              "Still falling = train longer. The worksheet gives four curves to diagnose; do not show "
                              "them here.")


class L23_S6_Stop(Base):
    def construct(self):
        hd = header("Early stopping with patience")
        self.play(FadeIn(hd))
        vals = [0.80, 0.55, 0.50, 0.52, 0.49, 0.51, 0.53]
        tb = table([["epoch"] + [str(i + 1) for i in range(7)],
                    ["val loss"] + [f"{v:.2f}" for v in vals]], [1.7] + [1.05] * 7, 0.65, 22)
        under(tb, hd, 0.6); keep_in(tb)
        self.play(FadeIn(tb))
        rule = T("Patience 2: stop after 2 epochs in a row with no new best.", 24).next_to(tb, DOWN, buff=0.5)
        self.play(FadeIn(rule))
        self.ask("At which epoch does training stop, and which weights do we keep?", -2.6,
                 notes="Half a minute alone, then walk along the row with the class.")
        best = 99
        bad = 0
        log = VGroup()
        for i, v in enumerate(vals):
            cell = tb[1][i + 1][0]
            if v < best:
                best, bad, col, s = v, 0, GREEN, f"epoch {i + 1}: new best {v:.2f}"
            else:
                bad += 1
                col, s = RED, f"epoch {i + 1}: no better ({bad} of 2)"
            self.play(cell.animate.set_fill(col, 0.35), run_time=0.3)
            t = T(s, 22, col)
            log.add(t)
            t.next_to(rule, DOWN, buff=0.4 + 0.42 * (i % 4)).align_to(rule, LEFT).shift(RIGHT * (5.0 if i >= 4 else 0))
            self.play(FadeIn(t), run_time=0.3)
            if bad == 2:
                break
        self.next_slide(notes="Epoch 4 is worse, but epoch 5 is a new best, so the counter resets. Epochs 6 and 7 fail.")
        res = card("Stop after epoch 7. Keep the epoch 5 weights.", 7.6, 0.8, fill=PALE, stroke=ORANGE, size=24)
        res.move_to([0, -3.4, 0])
        self.play(FadeIn(res))
        self.next_slide(notes="In Keras or skorch this is one callback. In plain PyTorch you save the best state_dict.")


class L23_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Learning rate first: too small crawls, too big blows up",
                   "Epoch = all rows once; step = one mini-batch",
                   "Read curves for level, gap and shape; stop early"],
                  "diagnose four training curves", "regularising and retraining networks")


# =============================== Lecture 24 ===============================
class L24_S1_Title(Base):
    def construct(self):
        self.title("Regularising and", "Retraining Networks", 24, 13,
                   "Networks overfit easily. Today: the fixes, and when a network is worth it at all.")


class L24_S2_Dropout(Base):
    def construct(self):
        hd = header("Dropout: switch neurons off at random")
        self.play(FadeIn(hd))
        lay = [VGroup(*[neuron("", c, 0.24) for _ in range(n)]).arrange(DOWN, buff=0.28)
               for n, c in [(4, GREY), (6, ORANGE), (6, ORANGE), (1, GREEN)]]
        netg = VGroup(*lay).arrange(RIGHT, buff=1.3).move_to([-2.0, -0.6, 0])
        keep_in(netg, 0.5)
        edges = VGroup(*[Line(a.get_right(), b.get_left(), color="#9AA6BD", stroke_width=2)
                         for i in range(3) for a in lay[i] for b in lay[i + 1]])
        self.play(Create(edges), FadeIn(netg))
        self.next_slide(notes="A small network with two hidden layers of six.")
        rng = np.random.default_rng(4)
        txt = lines(["p = 0.3: each step,", "about 30% of hidden", "neurons are off.", "",
                     "No single neuron can", "be relied on, so the", "net spreads what", "it learns."], 24)
        side(txt, netg, 0.7)
        crosses = None
        for step in range(3):
            off = [(l, j) for l in (1, 2) for j in range(6) if rng.random() < 0.3]
            g = VGroup(*[Cross(lay[l][j][0], stroke_color=RED, stroke_width=5, scale_factor=0.9) for l, j in off])
            dim = [lay[l][j] for l, j in off]
            if crosses is None:
                self.play(FadeIn(g), *[m.animate.set_opacity(0.25) for m in dim])
                self.play(FadeIn(txt[:3]))
            else:
                self.play(FadeOut(crosses[0]), *[m.animate.set_opacity(1) for m in crosses[1]])
                self.play(FadeIn(g), *[m.animate.set_opacity(0.25) for m in dim])
            crosses = (g, dim)
            self.next_slide(notes=["Step 1: a random set is switched off for this mini-batch.",
                                   "Step 2: a different random set.",
                                   "At prediction time all neurons are on (outputs rescaled)."][step])
        self.play(FadeOut(crosses[0]), *[m.animate.set_opacity(1) for m in crosses[1]], FadeIn(txt[3:]))
        self.next_slide(notes="Like a random forest averaging many trees: dropout trains many thinned networks at once.")


class L24_S3_Decay(Base):
    def construct(self):
        hd = header("Weight decay = ridge for networks")
        self.play(FadeIn(hd))
        eq = card("loss = MSE  +  λ × (sum of squared weights)", FW - 1.2, 1.0, size=28)
        under(eq, hd, 0.6)
        self.play(FadeIn(eq))
        self.next_slide(notes="Exactly the ridge penalty from lecture 10, applied to every weight in the network.")
        ax, deco = axes([0, 8, 1], [-3, 3, 1], "weight number", "weight value", 5.2, 3.2)
        plot_left(ax, deco, -2.4, -1.6)
        rng = np.random.default_rng(2)
        w0 = np.clip(rng.normal(0, 1.4, 8), -2.4, 2.4)
        bars = VGroup(*[Rectangle(width=0.4, height=abs(v) * 3.2 / 6, fill_color=BLUE, fill_opacity=1,
                                  stroke_width=0).move_to(ax.c2p(i + 0.5, v / 2)) for i, v in enumerate(w0)])
        self.play(Create(ax), FadeIn(deco), FadeIn(bars))
        small = VGroup(*[Rectangle(width=0.4, height=max(0.02, abs(v) * 0.35 * 3.2 / 6), fill_color=GREEN,
                                   fill_opacity=1, stroke_width=0).move_to(ax.c2p(i + 0.5, v * 0.35 / 2))
                         for i, v in enumerate(w0)])
        txt = lines(["Bigger λ:", "weights shrink,", "smoother fit,", "less overfit.", "", "In PyTorch:",
                     "Adam(...,", "  weight_decay=1e-4)"], 24)
        txt[0].set_color(GREEN)
        side(txt, ax, 0.5)
        self.play(bars.animate.set_opacity(0.2), FadeIn(small), FadeIn(txt))
        self.next_slide(notes="Large weights make sharp kinks; shrinking them smooths the function. "
                              "Try 1e-5 to 1e-3 on the validation set.")


class L24_S4_Scale(Base):
    def construct(self):
        hd = header("Scale the inputs first")
        self.play(FadeIn(hd))
        tb = table([["feature", "typical value", "after scaling"],
                    ["melting point (K)", "1,800", "0.4"],
                    ["electronegativity", "1.9", "-0.2"],
                    ["atomic volume (Å³)", "18", "1.1"]], [3.6, 2.6, 2.6], 0.65, 24)
        under(tb, hd, 0.6); keep_in(tb)
        self.play(FadeIn(tb[:3]), FadeIn(tb[3]))
        self.play(*[FadeIn(tb[r][2][1]) for r in range(1, 4)])
        self.next_slide(notes="StandardScaler: subtract the mean, divide by the standard deviation, using the "
                              "training set only (lecture 15 leakage).")
        msg = bullets(["Unscaled: one big feature drives huge gradients → NaN",
                       "Trees did not care; networks do",
                       "Fit the scaler inside the pipeline, on training folds only"], 26)
        msg.next_to(tb, DOWN, buff=0.6).align_to(tb, LEFT)
        keep_in(msg)
        self.play(LaggedStart(*[FadeIn(m) for m in msg], lag_ratio=0.3))
        self.next_slide(notes="Most 'my network will not train' problems in student projects are unscaled inputs.")


class L24_S5_Size(Base):
    def construct(self):
        hd = header("When is a network worth it?")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 6, 1], [0, 1, 0.25], "training rows (log scale)", "test error", 5.4, 3.8)
        plot_left(ax, deco, -2.4, -0.8)
        rf = lambda x: 0.30 + 0.55 * math.exp(-x / 1.4)
        nn = lambda x: 0.12 + 0.85 * math.exp(-x / 2.0)
        self.play(Create(ax), FadeIn(deco))
        self.play(Create(curve(ax, rf, 0.2, 6, GREEN)))
        self.play(FadeIn(T("forest", 22, GREEN).next_to(ax.c2p(6, rf(6)), UP, buff=0.1).shift(LEFT * 0.4)))
        self.play(Create(curve(ax, nn, 0.2, 6, ORANGE)))
        self.play(FadeIn(T("network", 22, ORANGE).next_to(ax.c2p(6, nn(6)), DOWN, buff=0.1).shift(LEFT * 0.4)))
        self.next_slide(notes="Schematic learning curves. Forests learn quickly from little data and then level off. "
                              "Networks start worse and keep improving with more data.")
        txt = lines(["Small data:", "forest or ridge.", "", "Big data, images,", "structures:", "network."], 26)
        txt[0].set_color(GREEN); txt[3].set_color(ORANGE)
        side(txt, ax, 0.5)
        self.play(FadeIn(txt))
        self.next_slide(notes="Where the curves cross depends on the problem. For Magpie band gaps it is a few thousand "
                              "rows. The worksheet has a real version to read.")


class L24_S6_Retrain(Base):
    def construct(self):
        hd = header("Seeds and retraining")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 6, 1], [0.3, 0.6, 0.1], "random seed", "val MAE (eV)", 4.6, 3.0, ynum=[0.3, 0.4, 0.5, 0.6])
        plot_left(ax, deco, -3.0, 0.4)
        vals = [0.44, 0.49, 0.46, 0.52, 0.45]
        dots = VGroup(*[Dot(ax.c2p(i + 1, v), radius=0.1, color=BLUE) for i, v in enumerate(vals)])
        mean = DashedLine(ax.c2p(0.3, np.mean(vals)), ax.c2p(5.7, np.mean(vals)), color=ORANGE, stroke_width=4)
        self.play(Create(ax), FadeIn(deco), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.2))
        self.play(Create(mean))
        t = lines(["Same data, same code.", "Report mean ± spread:", "0.47 ± 0.03 eV"], 24)
        t[2].set_color(ORANGE)
        side(t, ax, 0.5)
        self.play(FadeIn(t))
        self.next_slide(notes="Random initial weights and shuffling change the result. Never compare two models on one "
                              "run each.")
        boxes, arrows = flow(["new data\narrives", "fine-tune\n(small lr)", "score old AND\nnew test sets"], 2.8, 1.0, 22, 0.5)
        boxes.move_to([0, -2.7, 0]); arrows.shift(boxes.get_center() - boxes.get_center())
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.06, color=GREY, stroke_width=4)
                          for i in range(2)])
        self.play(FadeIn(boxes), *[GrowArrow(a) for a in arrows])
        self.next_slide(notes="Fine-tuning starts from the old weights. Check the old test set so the model has not "
                              "forgotten what it knew. Retraining from scratch on everything is the safe alternative.")


class L24_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Dropout and weight decay fight overfitting",
                   "Scale inputs; report mean ± spread over seeds",
                   "Small tables: forest first. Big or structured data: network"],
                  "pick the fix for each symptom", "convolutional networks for images")
