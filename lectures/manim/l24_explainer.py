"""MSE-242 Lecture 24: regularising and retraining networks, as a concept explainer (real band-gap data)."""
import warnings

import nets
from bandgap_data import load
from explainer import *
from explainer import Explainer
from w13 import L24_S2_Dropout

warnings.filterwarnings("ignore")


class L24_Regularise(Explainer):
    def construct(self):
        X, y, _ = load()
        from sklearn.model_selection import train_test_split as tts
        A, _, a, _ = tts(X, y, test_size=0.2, random_state=0)
        A, V, a, v = tts(A, a, test_size=0.2, random_state=0)
        self.ns.update(np=np, train=nets.train, scaled=nets.scaled, X_pool=A, y_pool=a, X_val=V, y_val=v)
        self.title("Regularising and", "Retraining Networks", 24, 13,
                   "Networks overfit easily. Today: the fixes, tested on real band gaps, and when a network is worth it at all.")
        self.cures()
        self.scaling()
        self.size()
        self.seeds()
        self.closing(["Dropout and weight decay fight overfitting",
                      "Scale inputs; report mean ± spread over seeds",
                      "Small tables: forest first. Big or structured data: network"],
                     "pick the fix for each symptom", "convolutional networks for images")

    def curve_axes(self, top=1.0, epochs=300):
        return plot([0, epochs, 100], [0, top, top / 4], "epoch", "MAE (eV)", xnum=[0, 100, 200, 300], ynum=[0, top / 2, top], w=8.0, h=2.0)

    def curves(self, v, sets):
        """sets: (values, colour, label, up?)"""
        out, e = [], list(range(0, 300, 6))
        for vals, col, label, up in sets:
            out += [Create(polyline(v.ax, e, vals[e], col)),
                    FadeIn(T(label, 18, col).next_to(v.ax.c2p(300, vals[-1]), UP if up else DOWN, buff=0.08).shift(LEFT * 0.7))]
        return out

    # ------------------------------------------------------------ 1
    def cures(self):
        self.concept("1  400 rows, 17,153 weights", [
            "A network with far more weights than rows can memorise.",
            "Then training error says nothing about new compounds.",
            "Three cures: <b>stop early</b>, <b>dropout</b>, <b>weight decay</b>.",
        ], notes="132 x 128 + 128 weights and biases into the hidden layer, 128 + 1 out: 17,153. A typical lab data set is a few hundred rows.")
        self.chunk('''
            rows = np.random.default_rng(0).choice(len(X_pool), 400, replace=False)
            X, y = X_pool.iloc[rows], y_pool.iloc[rows]
            Z, Z_val = scaled(X, X_val)
            train_mae, val_mae = train(Z, y, Z_val, y_val, hidden=128)
            print(f"training {train_mae[-1]:.2f}   validation {val_mae[-1]:.2f}")
            print(f"best validation {val_mae.min():.2f}, epoch {val_mae.argmin()}")
        ''', visual=self.curve_axes, after=lambda v: self.curves(v, [(self.ns["train_mae"], BLUE, "training", False),
                                                                     (self.ns["val_mae"], ORANGE, "validation", True)]),
            notes="train() is the loop from lecture 22, here for 300 epochs on 400 compounds.",
            answer_notes="Training error about 0.11 eV, validation about 0.75 and rising since roughly epoch 45. Stopping early "
                         "would have given 0.64. That is the first cure and it costs nothing.")
        self.embed(L24_S2_Dropout)

        def both(name):
            return lambda v: self.curves(v, [(self.ns["val_mae"], ORANGE, "no cure", True), (self.ns[name], GREEN, "with cure", False)])

        self.chunk('''
            _, val_drop = train(Z, y, Z_val, y_val, hidden=128, dropout=0.5)
            print(f"validation after 300 epochs: {val_drop[-1]:.2f}")
        ''', kind="predict", title="1  400 rows, 17,153 weights",
            prompt="Half of the hidden neurons are off at every step. Does validation error get worse or better than 0.75?",
            visual=self.curve_axes, after=both("val_drop"), notes="The picture shows validation error only.",
            answer_notes="Better: about 0.63, and it stays flat instead of climbing. The network can no longer rely on any single neuron.")
        self.chunk('''
            _, val_decay = train(Z, y, Z_val, y_val, hidden=128,
                                 weight_decay=0.1)
            print(f"validation after 300 epochs: {val_decay[-1]:.2f}")
        ''', kind="cold", prompt="Weight decay adds λ × (sum of squared weights) to the loss. Which week 5 model is that? "
                                 "Will it help here?",
            visual=self.curve_axes, after=both("val_decay"), notes="Lecture 10 again, now for every weight in the network.",
            answer_notes="It is ridge. Validation about 0.62. In PyTorch it is one argument of the optimiser: weight_decay. 0.1 is large; "
                         "usual values run from 1e-5 to 1e-2, so try several on the validation set.")

    # ------------------------------------------------------------ 2
    def scaling(self):
        self.concept("2  Scale the inputs first", [
            "Melting points run to thousands, electronegativity to 4.",
            "One huge input means huge slopes for its weights.",
            "Each step then <b>overshoots</b>.",
        ], notes="Trees did not care about units. Networks do, for the same reason as kNN and gradient descent in earlier weeks.")

        def ax():
            return plot([0, 60, 20], [0, 12, 3], "epoch", "validation MAE (eV)", xnum=[0, 20, 40, 60], ynum=[0, 6, 12], w=8.0, h=2.0)

        def after(v):
            e = range(60)
            clip = np.minimum(self.ns["val_raw"][:60], 12)
            return [Create(polyline(v.ax, e, clip, RED)), Create(polyline(v.ax, e, self.ns["val_mae"][:60], GREEN)),
                    FadeIn(T("raw inputs", 18, RED).next_to(v.ax.c2p(12, 10), RIGHT, buff=0.1)),
                    FadeIn(T("scaled", 18, GREEN).next_to(v.ax.c2p(56, 0.7), UP, buff=0.12))]

        self.chunk('''
            _, val_raw = train(X, y, X_val, y_val, hidden=128)
            print("raw inputs, worst epoch:", val_raw.max().round(1), "eV")
            print("raw inputs, final:      ", val_raw[-1].round(1), "eV")
        ''', kind="predict", prompt="Same network, same rows, but the features are not scaled. What does the validation curve look like?",
            visual=ax, after=after, notes="Remind them: always predicting the mean gives about 1.1 eV.",
            answer_notes="It jumps to around 10 eV in the first epochs and ends near 1.1 eV, no better than predicting the mean. With other "
                         "losses or learning rates it can become NaN. Most 'my network will not train' problems are unscaled inputs.")

    # ------------------------------------------------------------ 3
    def size(self):
        self.concept("3  When is a network worth it?", [
            "Everyone says: networks need a lot of data.",
            "How much is a lot, for <b>our</b> problem?",
            "Give a forest and a network the same rows, and count.",
        ], notes="This is a learning curve, as in lecture 9.")
        ns_ = [100, 200, 400, 800, 1600, 2946]

        def ax():
            g = plot([0, 6, 1], [0.4, 0.8, 0.1], " ", "validation MAE", xnum=[1], ynum=[0.4, 0.6, 0.8], w=7.6, h=2.2)
            g[1][0][0].set_opacity(0)
            g.add(*[T(str(n), 18, GREY).next_to(g.ax.c2p(i + 0.3, 0.4), DOWN, buff=0.12) for i, n in enumerate(ns_)],
                  T("training rows", 20, GREY).next_to(g.ax.c2p(3, 0.4), DOWN, buff=0.42))
            return g

        def after(v):
            x = [i + 0.3 for i in range(6)]
            return [Create(polyline(v.ax, x, self.ns["net"], ORANGE)), Create(polyline(v.ax, x, self.ns["forest"], GREEN)),
                    FadeIn(T("network", 20, ORANGE).next_to(v.ax.c2p(5.3, self.ns["net"][-1]), UP, buff=0.12)),
                    FadeIn(T("forest", 20, GREEN).next_to(v.ax.c2p(5.3, self.ns["forest"][-1]), RIGHT, buff=0.12))]

        def forest_mae(X, y):
            from sklearn.ensemble import RandomForestRegressor
            f = RandomForestRegressor(100, max_features=0.33, random_state=0).fit(X, y)
            return float(np.abs(f.predict(self.ns["X_val"]) - self.ns["y_val"]).mean())

        self.ns["forest_mae"] = forest_mae
        self.chunk('''
            net, forest = [], []
            for n in [100, 200, 400, 800, 1600, 2946]:
                X, y = X_pool[:n], y_pool[:n]
                Z, Z_val = scaled(X, X_val)
                _, val = train(Z, y, Z_val, y_val, hidden=128, epochs=60)
                net.append(val.min())
                forest.append(forest_mae(X, y))
            print("network", np.round(net, 2))
            print("forest ", np.round(forest, 2))
        ''', kind="predict", prompt="From 100 to 2,946 rows: where does the network overtake the forest?", visual=ax, after=after,
            notes="Let them mark a number of rows on paper. The network even gets its best epoch, which flatters it slightly.",
            answer_notes="It never overtakes. The two tie at 100 and 200 rows, then the forest pulls ahead and stays there. "
                         "On tables this small, start with a forest. Networks win with much more data, or when the input has structure "
                         "a table cannot hold, such as images and crystals (next week). The crossing in the worksheet figure is a "
                         "sketch of that case.")

    # ------------------------------------------------------------ 4
    def seeds(self):
        self.concept("4  Train it again, get another score", [
            "The starting weights and the batches are random.",
            "Another seed gives another network.",
            "Compare models only when the gap is <b>larger than that spread</b>.",
        ], notes="Same lesson as cross-validation in lecture 10, with a new source of luck.")

        def ax():
            return plot([0.6, 0.72, 0.02], [0, 1, 1], "validation MAE (eV), one dot per seed", "", xnum=[0.6, 0.64, 0.68, 0.72], w=8.2, h=0.8)

        def after(v):
            return [LaggedStart(*[FadeIn(Dot(v.ax.c2p(min(max(s, 0.6), 0.72), 0.5), radius=0.12, color=BLUE), scale=2) for s in self.ns["scores"]],
                                lag_ratio=0.3)]

        self.chunk('''
            X, y = X_pool.iloc[rows], y_pool.iloc[rows]
            Z, Z_val = scaled(X, X_val)
            scores = [train(Z, y, Z_val, y_val, epochs=60, seed=s)[1][-1]
                      for s in range(5)]
            print(f"{np.mean(scores):.3f} ± {np.std(scores, ddof=1):.3f} eV")
        ''', visual=ax, after=after, notes="Same data, same code, five seeds.",
            answer_notes="A spread of about 0.01 eV here. It can be much larger for bigger networks. A colleague who claims an "
                         "improvement of 0.005 eV from one run each has shown nothing.")

        def steps():
            b, _ = flow(["new data\narrives", "fine-tune\n(small lr)", "score on OLD\nand NEW tests"], 2.8, 1.1, 22, 0.5)
            ar = VGroup(*[Arrow(b[i].get_right(), b[i + 1].get_left(), buff=0.06, color=GREY, stroke_width=4) for i in range(2)])
            return VGroup(b, ar)

        def show(v):
            self.play(v[0][2][0].animate.set_stroke(RED, 7), run_time=0.4)
            self.play(FadeIn(bullets(["Fine-tuning can overwrite what the network knew: check the old test set",
                                      "Safe alternative: retrain from scratch on old and new data together",
                                      "Few new rows: keep the learning rate small and stop early"], 24).next_to(v, DOWN, buff=0.6).set_x(0)))

        self.question("tps", "New measurements arrive for a trained network. Which of these three steps do people forget, and what "
                             "goes wrong then?", steps, show,
                      notes="One minute in pairs.", answer_notes="The last one, on the old test set. Fine-tuning on new chemistry can "
                      "quietly ruin the old predictions (called forgetting). Worksheet question 4 uses this.")
