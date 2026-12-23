# Manim sources for the lecture slides

One deck per lecture (30 in all). Each deck is a list of Manim scenes rendered with
[manim-slides](https://github.com/jeertmans/manim-slides) into a single offline reveal.js HTML file.

| File | Lectures |
|---|---|
| `mse242.py` | Shared style: 4:3 frame, colours, text, tables, axes, title and wrap-up slides |
| `early.py` | Lectures 1-10 (reuses the week 1-5 scenes in `../weekNN/wNN_concepts.py`) |
| `w06.py` ... `w16.py` | Lectures 11-30 except 15, two lectures per teaching week (no week 9) |
| `explainer.py` | Concept-explainer building blocks: code chunks that run while the deck renders, predict-then-click activities |
| `l15_explainer.py` | Lecture 15 as a concept explainer (one scene for the whole lecture) |
| `bandgap_data.py` | The 4,604 measured band gaps as a feature table for explainer decks (needs `matminer`) |

Scenes are named `LNN_Sk_Name`. To build a deck (needs `manim==0.19.1`, `manim-slides==5.7`, `pillow<12`):

```bash
./build_deck.sh w12.py L21_Neurons_and_layers L21_S1_Title L21_S2_Neuron L21_S3_Activations \
    L21_S4_Forward L21_S5_Bend L21_S6_Count L21_S7_Wrap
```

The script renders the scenes, then converts them with
`manim-slides convert ... --one-file --offline` into `out/<name>.html`. Copy that file to `_extra/slides/`.
No LaTeX is needed: all text uses Pango `Text`.

## Concept explainers

`l15_explainer.py` follows the CHE-226 concept explainers: a picture, a few lines of code, a click, then the
real output. Every number on screen is computed during the render, so changing the code changes the slide.

```bash
pip install matminer scikit-learn
./build_deck.sh l15_explainer.py L15_Leakage L15_Leakage   # about 3 minutes
```

If matminer cannot download the data, set `GAP_CSV` to a local copy (columns: formula, gap).

## Speaker notes

`next_slide(notes=...)` in these decks is written at the end of what the notes describe; `Base` in `mse242.py`
attaches them to that slide. In an explainer, `start_slide(notes)` gives notes to the slide about to start.
