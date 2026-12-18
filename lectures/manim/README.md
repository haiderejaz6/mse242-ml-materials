# Manim sources for the lecture slides

One deck per lecture (30 in all). Each deck is a list of Manim scenes rendered with
[manim-slides](https://github.com/jeertmans/manim-slides) into a single offline reveal.js HTML file.

| File | Lectures |
|---|---|
| `mse242.py` | Shared style: 4:3 frame, colours, text, tables, axes, title and wrap-up slides |
| `early.py` | Lectures 1-10 (reuses the week 1-5 scenes in `../weekNN/wNN_concepts.py`) |
| `w06.py` ... `w16.py` | Lectures 11-30, two lectures per teaching week (no week 9) |

Scenes are named `LNN_Sk_Name`. To build a deck (needs `manim==0.19.1`, `manim-slides==5.7`, `pillow<12`):

```bash
./build_deck.sh w12.py L21_Neurons_and_layers L21_S1_Title L21_S2_Neuron L21_S3_Activations \
    L21_S4_Forward L21_S5_Bend L21_S6_Count L21_S7_Wrap
```

The script renders the scenes, then converts them with
`manim-slides convert ... --one-file --offline` into `out/<name>.html`. Copy that file to `_extra/slides/`.
No LaTeX is needed: all text uses Pango `Text`.
