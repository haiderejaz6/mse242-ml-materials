# MSE-242 Machine Learning in Materials Engineering

Course site for MSE-242 at SCME, NUST: **https://haiderejaz6.github.io/mse242-ml-materials/**

Built with [Jupyter Book](https://jupyterbook.org) and published to GitHub Pages by the workflow in `.github/workflows/deploy.yml` on every push to `main`.

## Layout

| Path | What it holds |
|---|---|
| `intro.md`, `syllabus.md`, `schedule.md`, `readings.md` | Course pages |
| `lectures/weekNN/index.md` | Week page: Lecture A and B (slides, worksheet), notebook, reading |
| `lectures/weekNN/*.ipynb` | Lecture notebook (student copy, no speaker notes); opens in Colab from the site |
| `lectures/weekNN/wNN_concepts.py` | Week 1-5 Manim scenes (reused by lectures 1-10) |
| `labs.md`, `labs/*.ipynb`, `labs/data/` | Lab page, student lab notebooks (with blanks, no answers) and the data files they load |
| `lectures/manim/` | Manim sources for all 30 lecture decks |
| `lectures/weekNN/slide_code.md`, `_ext/slide_code.py` | Slide code pages, filled in from `lectures/manim/` when the site is built |
| `how-slides-are-made.md` | Guide: set up a Mac, change a slide, render it |
| `_extra/worksheets/*.pdf` | Student class worksheets, one per lecture, served at `/worksheets/` |
| `_extra/slides/*.html` | Rendered manim-slides decks, served at `/slides/` |
| `knowledge-graph.md`, `knowledge_graph/` | Knowledge graph page and its source: edit `topics.txt` or `related.txt`, then run `python knowledge_graph/build.py` |
| `_extra/knowledge-graph/` | Built graph (do not edit by hand), served at `/knowledge-graph/` |
| `_toc.yml`, `_config.yml` | Table of contents and book settings |

## Adding a week

1. Add `lectures/weekNN/index.md` and the notebook.
2. Copy the rendered decks to `_extra/slides/` and the student worksheets to `_extra/worksheets/`.
3. Add the week to `_toc.yml` and link it from `schedule.md`.

## Building locally

```bash
pip install -r requirements.txt
jupyter-book build .
# open _build/html/index.html
```
