# Week 5: Overfitting and honest testing

The most important idea in the course: a model is only as good as its error on materials it has never seen. This week we watch a flexible model memorise noise, use cross-validation to measure what really matters, and use regularisation to keep models in check. By the end of this week you should be able to recognise overfitting, run k-fold cross-validation, and explain what ridge and lasso do.

## Part 1: Concept slides

<a href="../../slides/W05_Overfitting.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. More flexible is not always better: polynomial fits and new data
2. The sweet spot between underfitting and overfitting
3. 5-fold cross-validation
4. Regularisation: ridge and lasso
5. Activity: which model would you use?

Scene source: [`w05_concepts.py`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/lectures/week05/w05_concepts.py).

## Part 2: Notebook

[Band-gap bowing and honest testing](W05_Bowing_and_cross_validation.ipynb). You fit curves to 23 measured SiGe alloy band gaps, use cross-validation to pick the polynomial degree, catch a model that only looks perfect, and let lasso choose features for a band-gap model.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**.

## Reading

- Géron, chapter 4 (polynomial regression, learning curves, regularised models).
- James et al., *An Introduction to Statistical Learning with Python*, chapters 5.1 and 6.2. See [Readings](../../readings.md).
