# Week 4: Linear regression

Our first model that we can fully take apart. Using DFT bulk moduli for 1,181 compounds, we fit a line, see how least squares and gradient descent find the best one, add more features, and learn how to report a model's error honestly. By the end of this week you should be able to fit and interpret a linear model, explain gradient descent and the learning rate, and compute MAE, RMSE and R2 against a baseline.

## Part 1: Concept slides

<a href="../../slides/W04_Linear_regression.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Which line is best? Residuals and least squares
2. Gradient descent: walking downhill, and what the learning rate does
3. Many features, one weight each: reading the weights
4. How good is the model? MAE, RMSE, R2 and the baseline, with a by-hand activity

Scene source: [`w04_concepts.py`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/lectures/week04/w04_concepts.py).

## Part 2: Notebook

[Bulk modulus from DFT data](W04_Bulk_modulus_regression.ipynb). You predict how stiff a compound is from its volume per atom, write gradient descent in 8 lines, then build a four-feature model and compare it with a baseline.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**.

## Reading

- Géron, chapter 4 (linear regression and gradient descent).
- James et al., *An Introduction to Statistical Learning with Python*, chapter 3. See [Readings](../../readings.md).
