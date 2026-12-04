# Week 1: Why ML in materials?

Why materials engineers need machine learning: the search space is too large for experiments or DFT alone, so models trained on existing data help narrow it down. By the end of this week you should be able to say what a machine learning model is, tell forward prediction from inverse design, and describe the steps from data to a useful model.

## Part 1: Concept slides

<a href="../../slides/W01_Why_ML_concepts.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. How many materials could we make? The size of the search space
2. Time to get one property value: experiment vs DFT vs a trained model
3. What machine learning is: learning a function from examples, then predicting new compounds instantly
4. Forward and inverse: predicting properties vs designing for them, with a think-pair-share
5. The materials informatics pipeline: data, features, model, validation, use

The slides are animated with [Manim](https://www.manim.community). The scene source is [`w01_concepts.py`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/lectures/week01/w01_concepts.py).

## Part 2: Notebook

[Can a model guess band gaps?](W01_Can_a_model_guess_band_gaps.ipynb) You guess the band gaps of six compounds, then compare your guesses with a random forest trained on 4,604 measured band gaps.

To run it yourself, open the notebook page, click the rocket icon at the top, and choose **Colab**. The first cell installs matminer, which takes about a minute.

## Reading

- Butler et al., "Machine learning for molecular and materials science", *Nature* 2018. See [Readings](../../readings.md).
- Géron, chapter 1 (the machine learning landscape).
