# Week 8: Comparing models fairly

How to avoid fooling yourself: leakage, pipelines, group splits, hyperparameter search and public benchmarks such as Matbench.

## Lecture A (lecture 15): Baselines, pipelines and leakage

<a href="../../slides/L15_Leakage.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Better than what? Two baselines and a forest on our band-gap data
2. Leak one: a step that saw the test rows (a good score from random numbers)
3. Leak two: relatives on both sides (predicting oxides with no oxides in training)

Every number in this deck is real output. Guess before you click.

Class worksheet: <a href="../../worksheets/L15_worksheet.pdf" target="_blank" rel="noopener">Find the leak</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 16): Hyperparameters and benchmarks

<a href="../../slides/L16_Hyperparameters_and_benchmarks.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Learned or chosen?
2. Let cross-validation choose: grid and random search
3. Train, validate, test: why the winner's score is too good
4. Benchmarks: same data, same splits, same metric
5. Mini-project 1

Every number in this deck is real output. Guess before you click.

Class worksheet: <a href="../../worksheets/L16_worksheet.pdf" target="_blank" rel="noopener">Design a fair comparison</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- Dunn et al., "Benchmarking materials property prediction methods: the Matbench test set and Automatminer", npj Comput. Mater. 2020.
- Géron, the end-to-end project chapter (pipelines and grid search).
