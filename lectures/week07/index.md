# Week 7: Decision trees and random forests

Models built from yes/no questions. A single tree is easy to read but overfits; a forest of trees is one of the strongest models for materials tables. We also ask which features matter.

## Lecture A (lecture 13): Decision trees

<a href="../../slides/L13_Decision_trees.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. A tree cuts feature space into boxes
2. Gini impurity picks the best question
3. Depth controls overfitting

Class worksheet: <a href="../../worksheets/L13_worksheet.pdf" target="_blank" rel="noopener">Grow the first split</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 14): Random forests and feature importance

<a href="../../slides/L14_Random_forests.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Average many wobbly trees; bootstrap samples
2. Disagreement between trees is information
3. Which element matters? Shuffle and see
4. A forest cannot go beyond its data

Every number in this deck is real output. Guess before you click.

Class worksheet: <a href="../../worksheets/L14_worksheet.pdf" target="_blank" rel="noopener">A forest of opinions</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- Géron, the chapters on decision trees and on ensemble learning and random forests.
