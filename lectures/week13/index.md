# Week 13: Training networks in practice

Learning rates, batches and optimisers; reading training curves; dropout, weight decay and early stopping; and when a network is worth the effort.

## Lecture A (lecture 23): Training dynamics

<a href="../../slides/L23_Training_dynamics.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. The learning rate decides everything
2. Epochs, batches, steps
3. SGD, momentum, Adam
4. How to read a pair of loss curves
5. Early stopping with patience

Class worksheet: <a href="../../worksheets/L23_worksheet.pdf" target="_blank" rel="noopener">Diagnose the training curves</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 24): Regularising and retraining networks

<a href="../../slides/L24_Regularising_networks.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. 400 rows, 17,153 weights: early stopping, dropout and weight decay
2. Scale the inputs first
3. When is a network worth it?
4. Seeds and retraining

Every number in this deck is real output. Guess before you click.

Class worksheet: <a href="../../worksheets/L24_worksheet.pdf" target="_blank" rel="noopener">Pick the fix</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- Géron, the chapter on training deep neural networks.
