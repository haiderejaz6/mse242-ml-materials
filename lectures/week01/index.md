# Week 1: Why ML in materials?

Why materials engineers need machine learning: the search space is too large for experiments or DFT alone, so models trained on existing data help narrow it down. By the end of this week you should be able to say what a machine learning model is, tell forward prediction from inverse design, and describe the steps from data to a useful model.

## Lecture A (lecture 1): Why ML in materials

<a href="../../slides/L01_Why_ML_in_materials.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. How many materials could we make? The size of the search space
2. Time to get one property value: experiment vs DFT vs a trained model
3. What machine learning is: learning a function from examples
4. Four jobs: forward prediction, classification, unsupervised, inverse design
5. The road through the semester

Class worksheet: <a href="../../worksheets/L01_worksheet.pdf" target="_blank" rel="noopener">What kind of ML problem is it?</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 2): The ML workflow end to end

<a href="../../slides/L02_ML_workflow.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. The materials informatics pipeline: data, features, model, validation, use
2. Hold some data back: training and test sets
3. Always ask: better than what? Lazy baselines

Class worksheet: <a href="../../worksheets/L02_worksheet.pdf" target="_blank" rel="noopener">You vs the model</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

[Can a model guess band gaps?](W01_Can_a_model_guess_band_gaps.ipynb) You guess the band gaps of six compounds, then compare your guesses with a random forest trained on about 4,600 other compounds.

To run it yourself, open the notebook page, click the rocket icon at the top, and choose **Colab**. The first cell installs matminer, which takes about a minute.

## Lab 1

[Meet the data](../../labs/Lab01_Meet_the_data.ipynb). You question the band-gap table, find two wrong rows in it, and predict gaps with a rule made from chemistry. Bring a Google account that works.

## Reading

- Butler et al., "Machine learning for molecular and materials science", *Nature* 2018. See [Readings](../../readings.md).
- Géron, chapter 1 (the machine learning landscape).
