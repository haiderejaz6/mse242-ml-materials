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

1. Average many wobbly trees
2. Each tree sees a bootstrap sample
3. Five trees, one steel
4. Which features matter? Shuffle and see
5. Forests cannot extrapolate

Class worksheet: <a href="../../worksheets/L14_worksheet.pdf" target="_blank" rel="noopener">A forest of opinions</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). Scene sources are in [`lectures/manim`](https://github.com/haiderejaz6/mse242-ml-materials/tree/main/lectures/manim).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- Géron, the chapters on decision trees and on ensemble learning and random forests.
