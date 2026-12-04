# MSE-242 Machine Learning in Materials Engineering

Course site for MSE-242 at SCME, NUST: **https://haiderejaz6.github.io/mse242-ml-materials/**

Built with [Jupyter Book](https://jupyterbook.org) and published to GitHub Pages by the workflow in `.github/workflows/deploy.yml` on every push to `main`.

## Layout

| Path | What it holds |
|---|---|
| `intro.md`, `syllabus.md`, `schedule.md`, `readings.md` | Course pages |
| `lectures/weekNN/index.md` | Week page linking the slides and notebook |
| `lectures/weekNN/*.ipynb` | Lecture notebook (student copy, no speaker notes); opens in Colab from the site |
| `lectures/weekNN/wNN_concepts.py` | Manim scene source for the concept slides |
| `_extra/slides/*.html` | Rendered manim-slides decks, served at `/slides/` |
| `_toc.yml`, `_config.yml` | Table of contents and book settings |

## Adding a week

1. Add `lectures/weekNN/index.md`, the notebook and the scene source.
2. Copy the rendered deck to `_extra/slides/`.
3. Add the week to `_toc.yml` and link it from `schedule.md`.

## Building locally

```bash
pip install -r requirements.txt
jupyter-book build .
# open _build/html/index.html
```
