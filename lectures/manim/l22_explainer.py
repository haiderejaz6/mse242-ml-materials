"""MSE-242 Lecture 22: loss, backprop and PyTorch, as a concept explainer (real band-gap data)."""
import warnings

import torch
from torch import nn

import nets
from bandgap_data import load
from explainer import *
from explainer import Explainer
from w12 import L22_S2_Hill, L22_S3_Chain, L22_S4_Loop

warnings.filterwarnings("ignore")


class L22_Backprop(Explainer):
    def construct(self):
        self.ns["X"], self.ns["y"], _ = load()
        self.ns.update(np=np, torch=torch, nn=nn, train=nets.train, scaled=nets.scaled)
        self.title("Loss, Backprop", "and PyTorch", 22, 12,
                   "Last time the weights were given. Today: where do they come from?")
        self.embed(L22_S2_Hill)
        self.embed(L22_S3_Chain)
        self.torch_check()
        self.embed(L22_S4_Loop)
        self.curves()
        self.versus()
        self.closing(["Training walks downhill on the loss",
                      "Backprop = chain rule, backwards, reusing the forward pass",
                      "Watch validation loss; stop early; compare with a forest"],
                     "backprop one step by hand + find the missing line", "training dynamics: learning rate, batches, epochs")

    def torch_check(self):
        def chain():
            boxes, _ = flow(["x = 1", "h = ReLU(w1·x)", "y = w2·h", "L = (y - t)²"], 2.2, 0.7, 18, 0.3)
            ar = VGroup(*[Arrow(boxes[i + 1].get_bottom() + DOWN * 0.05, boxes[i].get_bottom() + DOWN * 0.05, path_arc=-1.0,
                                color=ORANGE, stroke_width=4, buff=0.05) for i in range(3)])
            return VGroup(boxes, ar)

        self.chunk('''
            w1 = torch.tensor(2.0, requires_grad=True)
            w2 = torch.tensor(0.5, requires_grad=True)
            h = torch.relu(w1 * 1.0)
            L = (w2 * h - 2.0) ** 2
            L.backward()
            print("dL/dw1 =", w1.grad.item(), "  dL/dw2 =", w2.grad.item())
        ''', kind="predict", title="Does PyTorch agree with us?",
            prompt="Same tiny network as the last slide. Which two numbers should PyTorch print?", visual=chain,
            notes="They have just worked these out by hand: ask for them before you click.",
            answer_notes="-1 and -4, the same as by hand. backward() walks the chain rule through every step it recorded. For a real "
                         "network it does this for thousands of weights at once.")

    def curves(self):
        self.concept("Now train on real band gaps", [
            "2,946 compounds to learn from, 737 to <b>validate</b> on.",
            "132 inputs, one hidden layer of 64, one output.",
            "After every epoch, score both sets and plot them.",
        ], notes="An epoch is one pass through the training rows. The test set stays locked, as in lecture 16.")

        def axes_():
            return plot([0, 300, 100], [0.2, 0.8, 0.2], "epoch", "MAE (eV)", xnum=[0, 100, 200, 300], ynum=[0.2, 0.4, 0.6, 0.8], w=8.0, h=2.3)

        def draw(v):
            a, b = self.ns["train_mae"], self.ns["val_mae"]
            e = list(range(0, 300, 6))
            k = int(b.argmin())
            return [Create(polyline(v.ax, e, a[e], BLUE)), Create(polyline(v.ax, e, b[e], ORANGE)),
                    FadeIn(T("training", 20, BLUE).next_to(v.ax.c2p(300, a[-1]), DOWN, buff=0.08).shift(LEFT * 0.5)),
                    FadeIn(T("validation", 20, ORANGE).next_to(v.ax.c2p(300, b[-1]), UP, buff=0.12).shift(LEFT * 0.5)),
                    Create(DashedLine(v.ax.c2p(k, 0.2), v.ax.c2p(k, 0.8), color=RED, stroke_width=4)),
                    FadeIn(T("best epoch", 18, RED).next_to(v.ax.c2p(k, 0.8), RIGHT, buff=0.1))]

        self.chunk('''
            from sklearn.model_selection import train_test_split
            A, test_X, a, test_y = train_test_split(X, y, test_size=0.2, random_state=0)
            X_tr, X_val, y_tr, y_val = train_test_split(A, a, test_size=0.2, random_state=0)
            Z_tr, Z_val = scaled(X_tr, X_val)
            train_mae, val_mae = train(Z_tr, y_tr, Z_val, y_val, epochs=300)
            print(f"training   {train_mae[-1]:.2f}")
            print(f"validation {val_mae[-1]:.2f}, best {val_mae.min():.2f}",
                  f"at epoch {val_mae.argmin()}")
        ''', kind="predict", prompt="Training error keeps falling for 300 epochs. Sketch what the validation error does.",
            visual=axes_, after=draw,
            notes="train() is the five-line loop from the last slide wrapped in a function; scaled() standardises with the training "
                  "rows only. Let students sketch both curves.",
            answer_notes="Training falls to about 0.3 eV. Validation flattens near 0.5 and then creeps up again: the U-curve of lecture "
                         "9, drawn against training time. Early stopping keeps the weights from the red line. It is the cheapest cure "
                         "for overfitting.")

    def versus(self):
        def bars():
            return hbars([("neural network", self.ns["val_mae"].min(), ORANGE, f"{self.ns['val_mae'].min():.2f} eV"),
                          ("random forest", self.ns["rf"], GREEN, f"{self.ns['rf']:.2f} eV")], unit=8.0, hidden=(1,))

        self.chunk('''
            from sklearn.ensemble import RandomForestRegressor
            forest = RandomForestRegressor(100, max_features=0.33,
                                           random_state=0)
            forest.fit(X_tr, y_tr)
            rf = np.abs(forest.predict(X_val) - y_val).mean()
            print(round(rf, 2))
        ''', kind="predict", title="Network or forest on a table?",
            prompt="Same training rows, same validation rows, no tuning. Does the forest beat the network?",
            visual=bars, after=lambda v: reveal(v[1]), notes="Vote with hands: network, forest, or a tie.",
            answer_notes="The forest wins: about 0.44 against 0.50 eV, with no scaling, no epochs and no learning rate. More tuning "
                         "would close part of the gap. On a few thousand rows of a table, start with a forest. Networks earn their "
                         "place on images (week 14) and atomic structures (weeks 14 and 15).")
