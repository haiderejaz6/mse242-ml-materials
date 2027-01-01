# Week 2: Where materials data comes from

Every model in this course learns from data, so this week looks at where that data comes from and how far to trust it. Property values come from experiments (scarce and noisy) or from DFT calculations (plentiful but systematically biased), and databases mix the two. By the end of this week you should be able to query the Materials Project, explain why DFT (PBE) band gaps are too small, and spot common problems in a materials dataset.

## Lecture A (lecture 3): Experiment, DFT and their errors

<a href="../../slides/L03_Experiment_DFT_errors.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Where materials data comes from: experiment and DFT
2. PBE band gaps vs experiment
3. Formation energy and the convex hull

Class worksheet: <a href="../../worksheets/L03_worksheet.pdf" target="_blank" rel="noopener">Energies, hulls and gap errors</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 4): Databases and dirty data

<a href="../../slides/L04_Databases_and_dirty_data.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Open materials databases
2. Messy data: what goes wrong
3. A cleaning checklist

Class worksheet: <a href="../../worksheets/L04_worksheet.pdf" target="_blank" rel="noopener">Find the dirty data</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

[Query the Materials Project](W02_Query_the_Materials_Project.ipynb). You ask the Materials Project for every TiO2 entry, then compare its PBE band gaps for 26 compounds with measured values.

You need a free Materials Project API key: log in at [materialsproject.org](https://next-gen.materialsproject.org) and copy the key from your dashboard. The notebook asks for it without displaying it. Never paste your key into a notebook you share.

To run it, open the notebook page, click the rocket icon at the top and choose **Colab**. The first cell installs matminer and mp-api.

## Lab 2

[Clean a database export](../../labs/Lab02_Clean_a_database_export.ipynb). You find the faults in a table of bulk moduli, use elasticity to catch the ones that look normal, and query the Materials Project. Bring your API key.

## Reading

- Jain et al., "Commentary: The Materials Project", *APL Materials* 2013.
- Géron, chapter 2 (getting and cleaning the data).
