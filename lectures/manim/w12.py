"""MSE-242 Week 12 decks: Lecture 21 (neurons and layers), Lecture 22 (backprop and PyTorch)."""
from mse242 import *
from manim import SurroundingRectangle, ReplacementTransform, Indicate


def net(sizes, xgap=2.4, ygap=1.3, labels=None, r=0.32):
    """Draw a layered network. Returns (layers, edges) where layers[i][j] is a neuron group."""
    layers = VGroup()
    cols = [BLUE, ORANGE, ORANGE, GREEN]
    for i, n in enumerate(sizes):
        col = GREEN if i == len(sizes) - 1 else (GREY if i == 0 else ORANGE)
        lay = VGroup(*[neuron(labels[i][j] if labels else "", col, r) for j in range(n)])
        lay.arrange(DOWN, buff=ygap - 2 * r)
        lay.move_to([i * xgap, 0, 0])
        layers.add(lay)
    layers.move_to(ORIGIN)
    edges = VGroup()
    for i in range(len(sizes) - 1):
        for a in layers[i]:
            for b in layers[i + 1]:
                edges.add(Line(a[0].get_right(), b[0].get_left(), color="#9AA6BD", stroke_width=3))
    return layers, edges


# =============================== Lecture 21 ===============================
class L21_S1_Title(Base):
    def construct(self):
        self.title("Neurons and Layers", "", 21, 12,
                   "Today we open the black box. A neural network is linear regression with a kink, stacked.")


class L21_S2_Neuron(Base):
    def construct(self):
        hd = header("One neuron = weighted sum + bias, then a kink")
        self.play(FadeIn(hd))
        ins = VGroup(*[neuron(s, GREY) for s in ["x1", "x2", "x3"]]).arrange(DOWN, buff=0.7).move_to([-4.6, -0.6, 0])
        body = Circle(radius=0.75, color=BLUE, fill_color=LIGHT, fill_opacity=1).move_to([-1.0, -0.6, 0])
        sig = T("Σ", 44, BLUE, "BOLD").move_to(body)
        ws = VGroup()
        for k, (n_, w) in enumerate(zip(ins, ["w1", "w2", "w3"])):
            a = Arrow(n_.get_right(), body.get_left() + UP * (0.4 - 0.4 * k), buff=0.08, color=GREY, stroke_width=4)
            lab = T(w.replace("w", "w"), 22, ORANGE).move_to(a.get_center() + UP * 0.25)
            ws.add(VGroup(a, lab))
        self.play(FadeIn(ins), LaggedStart(*[GrowArrow(w[0]) for w in ws]), FadeIn(VGroup(*[w[1] for w in ws])))
        self.play(FadeIn(body), FadeIn(sig))
        bias = T("+ b", 24, ORANGE).next_to(body, UP, buff=0.2)
        self.play(FadeIn(bias))
        z = T("z = w1·x1 + w2·x2 + w3·x3 + b", 26).move_to([0, 2.1, 0])
        self.play(FadeIn(z))
        self.next_slide(notes="Everything up to here is exactly linear regression from week 4. "
                              "Weights and bias are the learnable numbers.")
        act = RoundedRectangle(width=1.6, height=1.0, corner_radius=0.12, color=GREEN, fill_color="#E8F5E9",
                               fill_opacity=1).move_to([1.8, -0.6, 0])
        at = T("ReLU", 24, GREEN, "BOLD").move_to(act)
        a1 = Arrow(body.get_right(), act.get_left(), buff=0.08, color=GREY, stroke_width=4)
        a2 = Arrow(act.get_right(), act.get_right() + RIGHT * 1.3, buff=0.08, color=GREY, stroke_width=4)
        out = T("output", 24).next_to(a2, RIGHT, buff=0.1)
        self.play(GrowArrow(a1), FadeIn(act, at), GrowArrow(a2), FadeIn(out))
        note = card("Linear regression + one bend.\nThe bend is the only new idea.", 8.0, 1.2, fill=PALE,
                    stroke=ORANGE, size=26).move_to([0, -3.0, 0])
        self.play(FadeIn(note))
        self.next_slide(notes="The activation function is applied to z. Without it, stacking neurons gives nothing new "
                              "(worksheet question 4).")


class L21_S3_Activations(Base):
    def construct(self):
        hd = header("Activation functions")
        self.play(FadeIn(hd))
        ax1, d1 = axes([-3, 3, 1], [-0.5, 3, 1], "z", "ReLU(z)", 4.2, 3.2, xnum=[-3, 0, 3], ynum=[0, 3])
        g1 = VGroup(ax1, d1).move_to([-2.6, -0.3, 0])
        keep_in(g1)
        c1 = curve(ax1, lambda z: max(0, z), -3, 3, BLUE)
        ax2, d2 = axes([-6, 6, 2], [0, 1, 0.5], "z", "sigmoid(z)", 4.2, 3.2, xnum=[-6, 0, 6], ynum=[0, 1])
        g2 = VGroup(ax2, d2).move_to([2.9, -0.3, 0])
        c2 = curve(ax2, lambda z: 1 / (1 + math.exp(-z)), -6, 6, ORANGE)
        keep_in(g2)
        self.play(Create(ax1), FadeIn(d1), Create(c1))
        t1 = T("max(0, z): off below zero", 22, BLUE).next_to(g1, DOWN, buff=0.3)
        self.play(FadeIn(t1))
        self.next_slide(notes="ReLU is the default for hidden layers: cheap, and it does not saturate for large z.")
        self.play(Create(ax2), FadeIn(d2), Create(c2))
        t2 = T("squashes to 0 to 1 (week 6!)", 22, ORANGE).next_to(g2, DOWN, buff=0.3)
        self.play(FadeIn(t2))
        self.next_slide(notes="Sigmoid is the logistic curve from lecture 11. One neuron with a sigmoid IS logistic "
                              "regression. Used at the output for probabilities; rarely in hidden layers now.")


class L21_S4_Forward(Base):
    def construct(self):
        hd = header("Forward pass: layer by layer")
        self.play(FadeIn(hd))
        layers, edges = net([2, 2, 1], 2.4, 2.0, [["x1", "x2"], ["h1", "h2"], ["y"]], 0.38)
        layers.move_to([-2.4, -0.4, 0])
        edges, = [VGroup(*[Line(a[0].get_right(), b[0].get_left(), color="#9AA6BD", stroke_width=3)
                           for i in range(2) for a in layers[i] for b in layers[i + 1]])]
        self.play(FadeIn(layers), Create(edges))
        wl = [("0.5", 0, 0.25), ("-1", 1, -0.3), ("0.5", 2, 0.3), ("1", 3, -0.25), ("2", 4, 0.28), ("3", 5, -0.28)]
        wtx = VGroup(*[T(s, 20, ORANGE, "BOLD").move_to(edges[i].point_from_proportion(0.22 if i < 4 else 0.5) + UP * dy)
                       for s, i, dy in wl])
        bt = T("bias -0.5", 20, ORANGE).next_to(layers[2], DOWN, buff=0.25)
        self.play(FadeIn(wtx), FadeIn(bt))
        self.next_slide(notes="Same 2-2-1 network as on the worksheet, but we use a different input here, so the "
                              "worksheet still has work in it. Hidden biases are zero.")
        xv = VGroup(T("= 1", 24, BLUE, "BOLD").next_to(layers[0][0], UP, buff=0.15),
                    T("= 2", 24, BLUE, "BOLD").next_to(layers[0][1], DOWN, buff=0.15))
        self.play(FadeIn(xv))
        self.ask("Work out\nh1, h2 and y\non paper.", 0.4, 3.4, 3.2, notes="Two minutes. The next clicks show each step. A common slip is to forget "
                 "the ReLU or the output bias.")
        calc = lines(["x = (1, 2)", "h1 = ReLU(0.5·1 + 0.5·2)", "   = ReLU(1.5) = 1.5",
                      "h2 = ReLU(-1·1 + 1·2)", "   = ReLU(1) = 1", "y = 2·1.5 + 3·1 - 0.5", "   = 5.5"], 20)
        calc.move_to([3.3, -0.4, 0])
        keep_in(calc)
        for i, rows in enumerate([[0], [1, 2], [3, 4], [5, 6]]):
            self.play(FadeIn(VGroup(*[calc[r] for r in rows])))
            if i == 1:
                self.play(FadeIn(T("1.5", 22, "#FFFFFF", "BOLD").move_to(layers[1][0]).shift(DOWN * 0.6).set_color(ORANGE)))
            if i == 2:
                self.play(FadeIn(T("1", 22, ORANGE, "BOLD").move_to(layers[1][1]).shift(DOWN * 0.6)))
            if i == 3:
                calc[6].set_color(GREEN)
                self.play(Indicate(layers[2]))
            self.next_slide(notes=["Feed the input in.", "Each hidden neuron: weighted sum, then ReLU.",
                                   "h2 is positive here, so it passes through. If its z were negative it would be 0.",
                                   "The output neuron has no activation: regression output can be any number."][i])


class L21_S5_Bend(Base):
    def construct(self):
        hd = header("Kinks add up to curves")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 4, 1], [-1, 4, 1], "x", "y", 5.4, 4.0, xnum=[0, 2, 4], ynum=[0, 2, 4])
        plot_left(ax, deco, -2.4, -0.9)
        self.play(Create(ax), FadeIn(deco))
        parts = [(lambda x: 0.4 * x, "0.4x"), (lambda x: 1.5 * max(0, x - 1.5), "+ 1.5·ReLU(x - 1.5)"),
                 (lambda x: -2.4 * max(0, x - 2.6), "- 2.4·ReLU(x - 2.6)")]
        acc = []
        txt = VGroup()
        prev = None
        for k, (f, s) in enumerate(parts):
            acc.append(f)
            g = (lambda fs: (lambda x: sum(h(x) for h in fs)))(list(acc))
            c = curve(ax, g, 0, 4, [GREY, ORANGE, BLUE][k])
            t = T(s, 22, [GREY, ORANGE, BLUE][k])
            txt.add(t)
            txt.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            side(txt, ax, 0.4)
            if prev is None:
                self.play(Create(c), FadeIn(t))
            else:
                self.play(ReplacementTransform(prev, c), FadeIn(t))
            prev = c
            self.next_slide(notes=["Start with a straight line.", "Add one ReLU neuron: the line bends at x = 1.5.",
                                   "Add another: it bends back. With enough hidden neurons you can trace almost any "
                                   "curve. That is the universal approximation idea."][k])
        msg = card("More neurons = more bends\n= more flexible = easier to overfit", 6.4, 1.2, fill=PALE,
                   stroke=ORANGE, size=24).move_to([1.6, -3.1, 0])
        keep_in(msg)
        self.play(FadeIn(msg))
        self.next_slide(notes="Same trade-off as polynomial degree in week 5 and tree depth in week 7.")


class L21_S6_Count(Base):
    def construct(self):
        hd = header("How many numbers does it learn?")
        self.play(FadeIn(hd))
        rule = card("parameters per layer = inputs × outputs + outputs", FW - 1.2, 0.9, size=26)
        under(rule, hd, 0.5)
        self.play(FadeIn(rule))
        tb = table([["layer", "weights", "biases", "total"],
                    ["132 → 64", "8,448", "64", "8,512"],
                    ["64 → 32", "2,048", "32", "2,080"],
                    ["32 → 1", "32", "1", "33"],
                    ["network", "", "", "10,625"]], [2.4, 1.9, 1.6, 1.9], 0.62, 24,
                   fills={(4, 3): PALE})
        tb.next_to(rule, DOWN, buff=0.45).set_x(0)
        for r in tb[:4]:
            self.play(FadeIn(r[0]), run_time=0.3)
        self.ask("132 features, layers of 64, 32 and 1. How many numbers does it learn?\nHundreds, thousands or millions?", -2.6,
                 notes="Vote, then fill in the table with the rule at the top.")
        for i, r in enumerate(tb):
            self.play(FadeIn(r[1:] if i < 4 else r), run_time=0.5)
        self.next_slide(notes="132 Magpie features feeding a small two-hidden-layer network.")
        warn = card("Band-gap data: 4,604 compounds.\nMore knobs than rows!", 7.0, 1.2, fill=PALE,
                    stroke=RED, size=26).next_to(tb, DOWN, buff=0.45)
        self.play(FadeIn(warn))
        self.next_slide(notes="This is why neural nets need lots of data, regularisation and early stopping. "
                              "On small tables a random forest often wins. We test that next lecture.")


class L21_S7_Wrap(Base):
    def construct(self):
        self.wrap(["A neuron: weighted sum + bias, then ReLU",
                   "Layers pass numbers forward; the output has no kink",
                   "Parameters grow fast: watch them against your data size"],
                  "a forward pass by hand (2-2-1 network)", "how the network learns its weights (backprop)")


# =============================== Lecture 22 ===============================
class L22_S1_Title(Base):
    def construct(self):
        self.title("Loss, Backprop", "and PyTorch", 22, 12,
                   "Last time the weights were given. Today: where do they come from?")


class L22_S2_Hill(Base):
    def construct(self):
        hd = header("Training = walking downhill on the loss")
        self.play(FadeIn(hd))
        ax, deco = axes([-1, 4, 1], [0, 5, 1], "one weight w", "loss", 5.4, 4.0, xnum=[0, 2, 4], ynum=[0, 5])
        plot_left(ax, deco, -2.4, -0.9)
        f = lambda w: 0.45 * (w - 2.2) ** 2 + 0.4
        c = curve(ax, f, -1, 4, BLUE)
        self.play(Create(ax), FadeIn(deco), Create(c))
        txt = lines(["Same as week 4:", "", "w ← w - lr × slope", "", "New problem:", "10,625 weights.",
                     "Need every slope,", "fast."], 24)
        txt[2].set_color(ORANGE); txt[4].set_color(RED)
        side(txt, ax, 0.5)
        w = -0.5
        d = Dot(ax.c2p(w, f(w)), radius=0.12, color=ORANGE)
        self.play(FadeIn(d), FadeIn(VGroup(*txt[:3])))
        for _ in range(5):
            w = w - 0.6 * 0.9 * (w - 2.2)
            self.play(d.animate.move_to(ax.c2p(w, f(w))), run_time=0.5)
        self.next_slide(notes="Gradient descent from lecture 8. The slope tells which way is downhill.")
        self.play(FadeIn(VGroup(*txt[3:])))
        self.next_slide(notes="Backpropagation is just an efficient way to get all the slopes at once using the "
                              "chain rule, working backwards from the loss.")


class L22_S3_Chain(Base):
    def construct(self):
        hd = header("Backprop: the chain rule, backwards")
        self.play(FadeIn(hd))
        labels = ["x = 1", "h = ReLU(w1·x)", "y = w2·h", "L = (y - t)²"]
        boxes, arrows = flow(labels, 2.4, 0.9, 20, 0.35)
        boxes.move_to([0, 1.8, 0]); keep_in(boxes)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, color=GREY,
                                stroke_width=4, max_tip_length_to_length_ratio=0.35) for i in range(3)])
        self.play(FadeIn(boxes), *[GrowArrow(a) for a in arrows])
        given = T("w1 = 2,  w2 = 0.5,  target t = 2", 24, ORANGE).next_to(boxes, DOWN, buff=0.35)
        self.play(FadeIn(given))
        self.next_slide(notes="A two-weight network so we can do it by hand. The worksheet uses different numbers.")
        fwd = lines(["Forward:  h = 2,  y = 1,  L = (1 - 2)² = 1"], 24, BLUE).next_to(given, DOWN, buff=0.35)
        self.play(FadeIn(fwd))
        self.next_slide(notes="Always do the forward pass first and keep the intermediate values: backprop reuses them.")
        tb = table([["slope", "chain rule", "value"],
                    ["dL/dy", "2(y - t)", "-2"],
                    ["dL/dw2", "dL/dy × h", "-4"],
                    ["dL/dh", "dL/dy × w2", "-1"],
                    ["dL/dw1", "dL/dh × x", "-1"]], [2.0, 3.0, 1.5], 0.56, 22)
        tb.next_to(fwd, DOWN, buff=0.35).set_x(-1.6)
        self.play(FadeIn(tb[0]))
        for r in tb[1:]:
            self.play(FadeIn(r), run_time=0.6)
        self.next_slide(notes="Each slope reuses the one before it. That reuse is why backprop is fast: one backward "
                              "sweep gives every gradient. dL/dw1 uses x because h = w1·x and h > 0, so ReLU passes "
                              "the slope through.")
        step = lines(["lr = 0.1", "w1: 2 → 2.1", "w2: 0.5 → 0.9", "y: 1 → 1.89", "L: 1 → 0.012"], 22)
        step[4].set_color(GREEN)
        side(step, tb, 0.5)
        self.play(FadeIn(step))
        self.next_slide(notes="Check: new h = 2.1, y = 0.9 × 2.1 = 1.89, L = 0.0121. One step, big drop. "
                              "Both weights moved up because both slopes were negative.")


class L22_S4_Loop(Base):
    def construct(self):
        hd = header("PyTorch does the slopes for you")
        self.play(FadeIn(hd))
        src = ("model = nn.Sequential(nn.Linear(132, 64), nn.ReLU(),\n"
               "                      nn.Linear(64, 1))\n"
               "opt = torch.optim.Adam(model.parameters(), lr=1e-3)\n"
               "\n"
               "for epoch in range(200):\n"
               "    opt.zero_grad()  # forget old slopes\n"
               "    pred = model(X_train)  # forward\n"
               "    loss = loss_fn(pred, y_train)\n"
               "    loss.backward()  # backprop\n"
               "    opt.step()  # downhill step")
        cb = code(src, 20)
        under(cb, hd, 0.5); keep_in(cb)
        self.play(FadeIn(cb[0]), FadeIn(cb[1][:4]))
        self.next_slide(notes="The model is the 132-64-1 network. Adam is gradient descent with a smarter step size.")
        self.play(FadeIn(cb[1][4:]))
        hl = SurroundingRectangle(cb[1][5:], color=ORANGE, buff=0.08)
        self.play(Create(hl))
        msg = card("Five lines, same every time.\nThe worksheet hides one: find it.", 7.4, 1.2, fill=PALE,
                   stroke=ORANGE, size=24).next_to(cb, DOWN, buff=0.4)
        self.play(FadeIn(msg))
        self.next_slide(notes="Every PyTorch training loop is these five lines. Forgetting zero_grad is the classic bug: "
                              "gradients pile up across steps.")


class L22_S5_Curves(Base):
    def construct(self):
        hd = header("Watch the loss curves")
        self.play(FadeIn(hd))
        ax, deco = axes([0, 200, 50], [0, 1.2, 0.5], "epoch", "MAE (eV)", 5.4, 4.0, xnum=[0, 100, 200], ynum=[0, 1])
        plot_left(ax, deco, -2.4, -0.9)
        tr = lambda e: 0.15 + 0.85 * math.exp(-e / 30)
        va = lambda e: 0.42 + 0.7 * math.exp(-e / 25) + 0.0000045 * max(0, e - 60) ** 2
        c1 = curve(ax, tr, 0, 200, BLUE)
        c2 = curve(ax, va, 0, 200, ORANGE)
        self.play(Create(ax), FadeIn(deco), Create(c1))
        l1 = T("train", 22, BLUE).next_to(ax.c2p(200, tr(200)), UP, buff=0.1)
        self.play(FadeIn(l1))
        self.next_slide(notes="Training loss always goes down if the learning rate is sane.")
        self.play(Create(c2))
        l2 = T("validation", 22, ORANGE).next_to(ax.c2p(200, va(200)), UP, buff=0.1).shift(LEFT * 0.6)
        es = 60 + 0
        best = min(range(0, 200), key=va)
        ln = DashedLine(ax.c2p(best, 0), ax.c2p(best, 1.2), color=RED, stroke_width=4)
        self.play(FadeIn(l2), Create(ln))
        txt = lines(["Validation turns", "up: overfitting.", "", "Early stopping:", "keep the weights", "from the lowest",
                     "validation point."], 24)
        txt[3].set_color(RED)
        side(txt, ax, 0.5)
        self.play(FadeIn(txt))
        self.next_slide(notes="This is the U-curve from week 5 drawn against training time instead of model size. "
                              "Early stopping is the cheapest regulariser for neural nets.")


class L22_S6_Versus(Base):
    def construct(self):
        hd = header("Neural net vs random forest on a table")
        self.play(FadeIn(hd))
        tb = table([["", "random forest", "neural net (MLP)"],
                    ["band gap MAE", "≈ 0.40 eV", "≈ 0.45 eV"],
                    ["tuning effort", "low", "high"],
                    ["scaling needed?", "no", "yes"],
                    ["training time", "seconds", "minutes"],
                    ["shines on", "small tables", "images, graphs, big data"]],
                   [2.8, 2.8, 3.6], 0.7, 22)
        under(tb, hd, 0.6); keep_in(tb)
        for r in tb:
            self.play(FadeIn(r), run_time=0.5)
        self.next_slide(notes="Indicative numbers for matbench_expt_gap with Magpie features; the notebook shows your own. "
                              "Say plainly: on a few thousand rows of tabular data, a forest is usually as good and much "
                              "easier. Neural nets earn their keep on images (week 14) and atomic structures (week 15).")
        msg = card("Use the simplest model that does the job.", FW - 1.2, 0.9, fill=PALE, stroke=ORANGE, size=26)
        msg.next_to(tb, DOWN, buff=0.5)
        self.play(FadeIn(msg))
        self.next_slide(notes="Demo next: the same split, a forest and an MLP, side by side.")


class L22_S7_Wrap(Base):
    def construct(self):
        self.wrap(["Training walks downhill on the loss",
                   "Backprop = chain rule, backwards, reusing the forward pass",
                   "Watch validation loss; stop early; compare with a forest"],
                  "backprop one step by hand + find the missing line", "training dynamics: learning rate, batches, epochs")
