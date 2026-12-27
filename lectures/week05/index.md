# Week 5: Overfitting and honest testing

The most important idea in the course: a model is only as good as its error on materials it has never seen. This week we watch a flexible model memorise noise, use cross-validation to measure what really matters, and use regularisation to keep models in check. By the end of this week you should be able to recognise overfitting, run k-fold cross-validation, and explain what ridge and lasso do.

## Lecture A (lecture 9): Curves and overfitting

<a href="../../slides/L09_Curves_and_overfitting.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. More flexible is not always better
2. The U-curve: underfitting and overfitting
3. High bias, high variance, and what validation data is for
4. Physics gives the curve a shape: band-gap bowing
5. Learning curves: would more data help?

Class worksheet: <a href="../../worksheets/L09_worksheet.pdf" target="_blank" rel="noopener">Which model is honest?</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 10): Cross-validation and regularisation

<a href="../../slides/L10_Cross_validation.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. One split is a noisy judge: k-fold cross-validation
2. A price on large weights: ridge and lasso
3. Choosing alpha, and reporting the spread

Every number in this deck is real output. Guess before you click.

Class worksheet: <a href="../../worksheets/L10_worksheet.pdf" target="_blank" rel="noopener">Cross-validation and alpha</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

[Band-gap bowing and honest testing](W05_Bowing_and_cross_validation.ipynb). You fit curves to 23 measured SiGe alloy band gaps, use cross-validation to pick the polynomial degree, catch a model that only looks perfect, and let lasso choose features for a band-gap model.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**.

## Reading

- Géron, chapter 4 (polynomial regression, learning curves, regularised models).
- James et al., *An Introduction to Statistical Learning with Python*, chapters 5.1 and 6.2. See [Readings](../../readings.md).
