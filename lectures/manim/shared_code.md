# Shared slide code

Every deck is built from these files. The scenes of each lecture are on that week's "slide code" page, and
[How the slides are made](../../how-slides-are-made.md) explains how to use them.

## Style and layout

Colours, text, cards, tables and axes, plus the title, "guess first" and wrap-up slides.

```{shared-code} mse242.py
```

## Concept explainer blocks

`concept` makes a text slide, `chunk` runs code and shows its output, and `question` asks before it answers.

```{shared-code} explainer.py
```

## Data

The band gaps and steels as feature tables.

```{shared-code} bandgap_data.py
```

```{shared-code} steels_data.py
```

## Training loop

The loop from lecture 22 as a function, used again in lecture 24.

```{shared-code} nets.py
```
