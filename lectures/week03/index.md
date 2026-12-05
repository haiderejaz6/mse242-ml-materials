# Week 3: Turning a material into numbers

A model only understands numbers, so a chemical formula has to become a row of features first. This week we build composition features by hand, see how many compounds form a feature matrix, and measure how similar two materials are. By the end of this week you should be able to compute a composition feature, explain why features must be standardised, and use nearest neighbours to find similar compounds.

## Part 1: Concept slides

<a href="../../slides/W03_Features.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. From a formula to a feature vector: Fe2O3 worked by hand
2. Many materials make a matrix: features X and target y
3. Distance as similarity, and the trap of features in different units
4. Activity: who is the nearest neighbour?

Scene source: [`w03_concepts.py`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/lectures/week03/w03_concepts.py).

## Part 2: Notebook

[Featurize compositions, find neighbours](W03_Featurize_and_find_neighbours.ipynb). You turn 4,604 formulas into 132 Magpie features each, see which features track the band gap, and find the compounds most similar to TiO2. The result shows what composition features cannot see.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**.

## Reading

- Ward et al., "A general-purpose machine learning framework for predicting properties of inorganic materials", *npj Computational Materials* 2016.
- Géron, chapter 2 (feature scaling).
