# Week 14: CNNs and graph networks

Convolutional networks for images of steel defects, and graph networks that read crystal structures directly.

## Lecture A (lecture 25): Convolutional networks

<a href="../../slides/L25_Convolutional_networks.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Why not feed pixels into an MLP?
2. Convolution: multiply, add, slide
3. A CNN: conv, ReLU, pool, repeat
4. A label for every pixel: U-Net
5. Transfer learning: borrow a trained network
6. Augmentation: free extra data

Class worksheet: <a href="../../worksheets/L25_worksheet.pdf" target="_blank" rel="noopener">Convolve by hand</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 26): Graph networks for crystals

<a href="../../slides/L26_Graph_networks.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Same formula, different material
2. A crystal as a graph
3. Message passing: listen to your neighbours
4. From atoms to one prediction
5. The graph does not care how you write it down

Class worksheet: <a href="../../worksheets/L26_worksheet.pdf" target="_blank" rel="noopener">A crystal as a graph</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- Xie and Grossman, "Crystal graph convolutional neural networks", Phys. Rev. Lett. 2018.
- Géron, the chapter on computer vision with CNNs.
