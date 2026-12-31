# Syllabus

## About the course

Machine learning now sits beside experiment and simulation as a third way of finding and understanding materials. This course teaches the core methods of machine learning through materials problems: predicting properties from composition, classifying metals and insulators, segmenting micrographs, and training neural networks on materials data.

You start with real materials data in week 1 and train your first model by week 3. One family of datasets (band gaps and formation energies from the Materials Project and matminer) runs through the semester, so each new method is compared on data you already know.

## What you need

- **From CS-117:** basic Python, pandas and plotting. Week 1 includes a short refresher.
- **A Google account** for Google Colab. All notebooks run there, so no local install is needed.
- **A free Materials Project API key** from week 2 onward ([materialsproject.org](https://next-gen.materialsproject.org/api)).

## How the course runs

| Part | What happens |
|---|---|
| Lectures | Animated concept slides, then a short live notebook on materials data. Each notebook ends with a no-laptop activity: reading code or answering a cold-call question. |
| Labs | One 3-hour lab a week, taught by the course instructor. You work in Colab on real materials data, and some labs give time to the semester project. See [Labs](labs.md). |
| Assignments | Two, one before the midterm and one before the final. See [Assignments](assignments.md). |

## How the course is organised

| Weeks | Block |
|---|---|
| 1–3 | Data and representation: where materials data comes from and how a material becomes numbers |
| 4–8 | Classical supervised learning: regression, validation, classification, trees and forests, fair model comparison |
| 9 | Mid-semester exams |
| 10–11 | Unsupervised learning and computer vision |
| 12–16 | Deep learning and frontiers: neural networks, CNNs, graph networks, ML interatomic potentials, inverse design |

Validation is taught early (week 5), so every model after it is judged properly. scikit-learn is used up to week 11 and PyTorch for neural networks from week 12.

## Tools

- [scikit-learn](https://scikit-learn.org) for classical machine learning
- [PyTorch](https://pytorch.org) for neural networks
- [matminer](https://hackingmaterials.lbl.gov/matminer/) for materials datasets and features
- [Materials Project API](https://docs.materialsproject.org) (`mp-api`) for DFT data
