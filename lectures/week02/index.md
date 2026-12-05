# Week 2: Where materials data comes from

Every model in this course learns from data, so this week looks at where that data comes from and how far to trust it. Property values come from experiments (scarce and noisy) or from DFT calculations (plentiful but systematically biased), and databases mix the two. By the end of this week you should be able to query the Materials Project, explain why DFT (PBE) band gaps are too small, and spot common problems in a materials dataset.

## Part 1: Concept slides

<a href="../../slides/W02_Data_sources.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Two ways to get a property value: experiment and DFT
2. Why DFT band gaps are systematically too small, and why a systematic error can be corrected
3. Activity: spot the problems in a merged dataset
4. Where to find materials data, and four questions to ask before trusting a number

Scene source: [`w02_concepts.py`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/lectures/week02/w02_concepts.py).

## Part 2: Notebook

[Query the Materials Project](W02_Query_the_Materials_Project.ipynb). You ask the Materials Project for every TiO2 entry, then compare its PBE band gaps for 26 compounds with measured values.

You need a free Materials Project API key: log in at [materialsproject.org](https://next-gen.materialsproject.org) and copy the key from your dashboard. The notebook asks for it without displaying it. Never paste your key into a notebook you share.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**. The first cell installs matminer and mp-api.

## Reading

- Jain et al., "Commentary: The Materials Project", *APL Materials* 2013.
- Géron, chapter 2 (getting and cleaning the data).
