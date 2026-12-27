# Week 11: Images as data

A micrograph is a table of numbers. We threshold, filter and cluster pixels to segment microstructures and measure phase fractions.

## Lecture A (lecture 19): Images as arrays

<a href="../../slides/L19_Images_as_arrays.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Zoom in until you see numbers
2. Two phases give two peaks
3. Otsu's method chooses the threshold for you
4. Smooth first: a 3 x 3 window slides
5. Know what your contrast means

Class worksheet: <a href="../../worksheets/L19_worksheet.pdf" target="_blank" rel="noopener">Threshold a micrograph patch</a> (PDF, done on paper in pairs at the end of the lecture).

## Lecture B (lecture 20): Segmenting microstructures

<a href="../../slides/L20_Segmenting_microstructures.html" target="_blank" rel="noopener"><strong>Open the slides</strong></a> (opens in a new tab). Use the right arrow or space to advance, and `F` for full screen.

The slides cover:

1. Pixels are data points: cluster them
2. Phase fraction, with an honest spread
3. When pixel clustering fails
4. Choose the technique for the question

Class worksheet: <a href="../../worksheets/L20_worksheet.pdf" target="_blank" rel="noopener">Phase fractions and techniques</a> (PDF, done on paper in pairs at the end of the lecture).

The slides are animated with [Manim](https://www.manim.community). See [the code behind this week's slides](slide_code.md), or [how to change and render them](../../how-slides-are-made.md).

## Notebook

The demo notebook for this week is posted when the week is taught.

## Reading

- DeCost and Holm, "A computer vision approach for automated analysis and classification of microstructural image data", Comput. Mater. Sci. 2015.
