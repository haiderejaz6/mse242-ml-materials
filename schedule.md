# Schedule

The plan for the semester. Topics may shift by a week as the term goes on; material is posted here as each week is taught.

| Week | Lecture topic | In-class demo (materials data) | Lab | Material |
|---|---|---|---|---|
| 1 | Why ML in materials: discovery, property prediction, structure–property links, informatics | Guess-the-band-gap game: the class vs a trained model | [Meet the data](labs/Lab01_Meet_the_data.ipynb) | [Slides, worksheets, notebook](lectures/week01/index.md) |
| 2 | Where materials data comes from: DFT, experiments, databases, and their known errors | Query the Materials Project live for oxides | [Clean a database export](labs/Lab02_Clean_a_database_export.ipynb) | [Slides, worksheets, notebook](lectures/week02/index.md) |
| 3 | Turning a material into numbers: composition features, vectors, matrices, distance | Featurize compositions with matminer; nearest neighbours of Si | [Features and neighbours by hand; project set-up](labs/Lab03_Build_features_and_find_neighbours.ipynb) | [Slides, worksheets, notebook](lectures/week03/index.md) |
| 4 | Linear regression: univariate and multivariate, least squares, gradient descent | Formation energy vs electronegativity difference; parity plot | Bulk modulus regression | [Slides, worksheets, notebook](lectures/week04/index.md) |
| 5 | Polynomial regression, overfitting, cross-validation, ridge and lasso | Band-gap bowing curve; learning curves | Cross-validation; project data card | [Slides, worksheets, notebook](lectures/week05/index.md) |
| 6 | Classification: logistic regression, confusion matrix, precision, recall, ROC | Metal vs insulator classifier | Metal or non-metal: choosing a threshold | [Slides and worksheets](lectures/week06/index.md) |
| 7 | Decision trees and random forests; feature importance | Steel yield strength from composition | Trees and forests on steels | [Slides and worksheets](lectures/week07/index.md) |
| 8 | Comparing models fairly: baselines, hyperparameter search, benchmarks | Matbench experimental band gap leaderboard | A fair contest on steels | [Slides and worksheets](lectures/week08/index.md) |
| 9 | Mid-semester exams | | | |
| 10 | Unsupervised learning: k-means, DBSCAN, PCA | Cluster Materials Project compounds; PCA map | Clusters and maps; project baseline | [Slides and worksheets](lectures/week10/index.md) |
| 11 | Computer vision I: images as arrays, segmentation by clustering | Segment steel micrographs with k-means | Phase fractions from micrographs | [Slides and worksheets](lectures/week11/index.md) |
| 12 | Neural networks I: neurons, layers, activations, loss, backpropagation | First PyTorch network for formation energy | First PyTorch network | [Slides and worksheets](lectures/week12/index.md) |
| 13 | Training in practice: learning rate, epochs, early stopping, dropout, retraining | Live training curves while changing one hyperparameter | Repairing training; project peer review | [Slides and worksheets](lectures/week13/index.md) |
| 14 | Types of networks: CNNs, graph networks for crystals, transfer learning | Pre-trained CNN on steel-surface defects | Steel defects with a CNN | [Slides and worksheets](lectures/week14/index.md) |
| 15 | ML interatomic potentials and the link to DFT | Relax a structure with MACE-MP or CHGNet and compare with DFT | Curves from an ML potential | [Slides and worksheets](lectures/week15/index.md) |
| 16 | Big data, inverse design, generative models, closed-loop labs | Case studies and project presentations | Project talks | [Slides and worksheets](lectures/week16/index.md) |

## Datasets used

| Dataset | What it gives | Weeks |
|---|---|---|
| [Materials Project](https://next-gen.materialsproject.org) via `mp-api` | DFT band gaps, formation energies, stability and elastic data for more than 200,000 materials | 2, 4, 6, 10 |
| [matminer datasets](https://hackingmaterials.lbl.gov/matminer/dataset_summary.html) | Ready tables such as `matbench_expt_gap`, `matbench_mp_gap` and `matbench_steels` | 1, 3–8, 12–13 |
| [Matbench](https://matbench.materialsproject.org) | Standard train/test tasks with a public leaderboard | 8 |
| UHCS micrograph database | About 1,000 labelled SEM images of ultrahigh-carbon steel | 11 |
| NEU steel surface defect dataset | 1,800 greyscale images in 6 defect classes | 14 |
| MACE-MP, CHGNet and [Matbench Discovery](https://matbench-discovery.materialsproject.org) | Pre-trained universal ML potentials and a leaderboard comparing them with DFT | 15 |
| OQMD, AFLOW, JARVIS-DFT | Other open DFT databases | 2 |
