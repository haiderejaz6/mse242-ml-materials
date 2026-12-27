# Week 4: Linear regression

Our first model that we can fully take apart. Using DFT bulk moduli for 1,181 compounds, we fit a line, see how least squares and gradient descent find the best one, add more features, and learn how to report a model's error honestly. By the end of this week you should be able to fit and interpret a linear model, explain gradient descent and the learning rate, and compute MAE, RMSE and R2 against a baseline.

## Lecture A (lecture 7): Fitting a line

<a href="../../slides/L07_Fitting_a_line.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Least squares: the best straight line
2. Error metrics: MAE and RMSE
3. R²: how much better than the mean?

Class worksheet: <a href="../../worksheets/L07_worksheet.pdf" target="_blank" rel="noopener">Fit a line, measure it honestly</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 8): Gradient descent and many features

<a href="../../slides/L08_Gradient_descent.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Gradient descent: walk downhill
2. The learning rate: step size
3. Many features, one weight each
4. One row times the weights, by hand
5. The parity plot

Class worksheet: <a href="../../worksheets/L08_worksheet.pdf" target="_blank" rel="noopener">Gradient descent by hand</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

[Bulk modulus from DFT data](W04_Bulk_modulus_regression.ipynb). You predict how stiff a compound is from its volume per atom, write gradient descent in 8 lines, then build a four-feature model and compare it with a baseline.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**.

## Reading

- Géron, chapter 4 (linear regression and gradient descent).
- James et al., *An Introduction to Statistical Learning with Python*, chapter 3. See [Readings](../../readings.md).
