# Manim sources for the lecture slides

One deck per lecture (30 in all). Each deck is a list of Manim scenes rendered with
[manim-slides](https://github.com/jeertmans/manim-slides) into a single offline reveal.js HTML file.

| File | Lectures |
|---|---|
| `mse242.py` | Shared style: 4:3 frame, colours, text, tables, axes, title and wrap-up slides |
| `early.py` | Lectures 1-10 (reuses the week 1-5 scenes in `../weekNN/wNN_concepts.py`) |
| `w06.py` ... `w16.py` | Lectures 11-30, two per teaching week (no week 9), and single scenes that the explainers reuse |
| `explainer.py` | Concept-explainer building blocks: code chunks that run while the deck renders, predict-then-click activities |
| `lNN_explainer.py` | Lectures 10, 12, 14, 15, 16, 18, 22 and 24 as concept explainers (one scene for the whole lecture) |
| `bandgap_data.py`, `steels_data.py` | The 4,604 band gaps and 312 steels as feature tables (need `matminer`) |
| `nets.py` | The lecture 22 training loop as a function, for lectures 22 and 24 (needs `torch`) |

Scenes are named `LNN_Sk_Name`. To build a deck (needs `manim==0.19.1`, `manim-slides==5.7`, `pillow<12`):

```bash
./build_deck.sh w12.py L21_Neurons_and_layers L21_S1_Title L21_S2_Neuron L21_S3_Activations \
    L21_S4_Forward L21_S5_Bend L21_S6_Count L21_S7_Wrap
```

The script renders the scenes, then converts them with
`manim-slides convert ... --one-file --offline` into `out/<name>.html`. Copy that file to `_extra/slides/`.
No LaTeX is needed: all text uses Pango `Text`.

## Concept explainers

These follow the CHE-226 concept explainers: a picture, a few lines of code, a click, then the real output.
Every number on screen is computed during the render, so changing the code changes the slide. Answer notes quote
the numbers, so read them again if a result changes.

```bash
pip install matminer scikit-learn torch
./build_deck.sh l15_explainer.py L15_Leakage L15_Leakage
```

| Deck | File | Scene |
|---|---|---|
| `L10_Cross_validation` | `l10_explainer.py` | `L10_CV` |
| `L12_Judging_a_classifier` | `l12_explainer.py` | `L12_Judging` |
| `L14_Random_forests` | `l14_explainer.py` | `L14_Forests` |
| `L15_Leakage` | `l15_explainer.py` | `L15_Leakage` |
| `L16_Hyperparameters_and_benchmarks` | `l16_explainer.py` | `L16_Tuning` |
| `L18_PCA_and_materials_maps` | `l18_explainer.py` | `L18_PCA` |
| `L22_Backprop_and_PyTorch` | `l22_explainer.py` | `L22_Backprop` |
| `L24_Regularising_networks` | `l24_explainer.py` | `L24_Regularise` |

If matminer cannot download the data, set `GAP_CSV` (columns: formula, gap) and `STEELS_CSV` to local copies.
In the band-gap table the non-zero gaps are measured, but the 0 eV entries come from DFT and a few are wrong.

## Guess-first pauses

In the other decks, `self.ask("question")` shows a question over an empty part of the slide and waits for a click before
the answer appears. `self.guess(title, question, options)` makes a whole slide that only asks.

## Speaker notes

`next_slide(notes=...)` in these decks is written at the end of what the notes describe; `Base` in `mse242.py`
attaches them to that slide. In an explainer, `start_slide(notes)` gives notes to the slide about to start.

Notes hold the answers, so the decks in `_extra/slides/` are published without them:

```bash
python strip_notes.py out/L15_Leakage.html ../../_extra/slides/L15_Leakage.html
```
