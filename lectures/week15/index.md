# Week 15: Machine-learned interatomic potentials

From DFT to ML potentials: energies and forces at a fraction of the cost, and how to use universal potentials such as MACE-MP and CHGNet without over-trusting them.

## Lecture A (lecture 27): From DFT to ML potentials

<a href="../../slides/L27_ML_potentials.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. The gap ML potentials fill
2. Force = minus the slope of the energy
3. What one molecular dynamics step does
4. Energy = sum of atom energies
5. Training data: energies AND forces
6. A property from the potential: bulk modulus

Class worksheet: <a href="../../worksheets/L27_worksheet.pdf" target="_blank" rel="noopener">Energy, forces and cost</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 28): Universal potentials in practice

<a href="../../slides/L28_Universal_potentials.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Trained on the Materials Project
2. Relax a crystal in six lines
3. What a relaxation does
4. Known weakness: too soft
5. Small errors, big consequences
6. How to use them: a funnel

Class worksheet: <a href="../../worksheets/L28_worksheet.pdf" target="_blank" rel="noopener">Trust or verify?</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- Batatia et al., "A foundation model for atomistic materials chemistry" (MACE-MP-0), 2023.
- Deng et al., "CHGNet as a pretrained universal neural network potential", Nat. Mach. Intell. 2023.
