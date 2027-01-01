# Week 3: Turning a material into numbers

A model only understands numbers, so a chemical formula has to become a row of features first. This week we build composition features by hand, see how many compounds form a feature matrix, and measure how similar two materials are. By the end of this week you should be able to compute a composition feature, explain why features must be standardised, and use nearest neighbours to find similar compounds.

## Lecture A (lecture 5): One formula, many numbers

<a href="../../slides/L05_One_formula_many_numbers.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. From a formula to a row of numbers
2. Statistics over the elements: MgCl₂ worked example
3. What composition cannot see: diamond vs graphite

Class worksheet: <a href="../../worksheets/L05_worksheet.pdf" target="_blank" rel="noopener">Featurize by hand</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 6): Vectors, distance and neighbours

<a href="../../slides/L06_Vectors_distance_neighbours.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Compounds as a feature matrix
2. Distance between compounds, and why to scale
3. One standard deviation, by hand
4. Nearest neighbours
5. k nearest neighbours: average, or vote

Class worksheet: <a href="../../worksheets/L06_worksheet.pdf" target="_blank" rel="noopener">Distances and neighbours</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

[Featurize compositions, find neighbours](W03_Featurize_and_find_neighbours.ipynb). You turn 4,604 formulas into 132 Magpie features each, see which features track the band gap, and find the compounds most similar to TiO2. The result shows what composition features cannot see.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**.

## Lab 3

[Build features and find neighbours](../../labs/Lab03_Build_features_and_find_neighbours.ipynb). You write your own features and nearest-neighbour model, and try to beat your Lab 1 rule. The last part starts the [semester project](../../projects.md).

## Reading

- Ward et al., "A general-purpose machine learning framework for predicting properties of inorganic materials", *npj Computational Materials* 2016.
- Géron, chapter 2 (feature scaling).
