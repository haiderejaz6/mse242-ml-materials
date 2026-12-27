# Week 12: Neural networks I

Neurons, layers and activations; how a network learns by backpropagation; and a first PyTorch model compared honestly with a random forest.

## Lecture A (lecture 21): Neurons and layers

<a href="../../slides/L21_Neurons_and_layers.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. One neuron = weighted sum + bias, then a kink
2. Activation functions
3. Forward pass: layer by layer
4. Kinks add up to curves
5. How many numbers does it learn?

Class worksheet: <a href="../../worksheets/L21_worksheet.pdf" target="_blank" rel="noopener">A forward pass by hand</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 22): Loss, backprop and PyTorch

<a href="../../slides/L22_Backprop_and_PyTorch.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Training = walking downhill on the loss
2. Backprop: the chain rule, backwards, checked in PyTorch
3. PyTorch does the slopes for you
4. Training and validation curves on real band gaps
5. Network or forest on a table?

Every number in this deck is real output. Guess before you click.

Class worksheet: <a href="../../worksheets/L22_worksheet.pdf" target="_blank" rel="noopener">Backprop one step</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- Géron, the chapters introducing neural networks and PyTorch.
- StatQuest: "Neural Networks Pt. 1" and "Backpropagation Main Ideas".
