# Schedule

The plan for the semester. Topics may shift by a week as the term goes on; material is posted here as each week is taught.

| Week | Lecture topic | In-class demo (materials data) | Material |
|---|---|---|---|
| 1 | Why ML in materials: discovery, property prediction, structure–property links, informatics | Guess-the-band-gap game: the class vs a trained model | [Slides and notebook](lectures/week01/index.md) |
| 2 | Where materials data comes from: DFT, experiments, databases, and their known errors | Query the Materials Project live for oxides || [Slides and notebook](lectures/week02/index.md) |
| 3 | Turning a material into numbers: composition features, vectors, matrices, distance | Featurize compositions with matminer; nearest neighbours of Si || [Slides and notebook](lectures/week03/index.md) |
| 4 | Linear regression: univariate and multivariate, least squares, gradient descent | Formation energy vs electronegativity difference; parity plot || [Slides and notebook](lectures/week04/index.md) |
| 5 | Polynomial regression, overfitting, cross-validation, ridge and lasso | Band-gap bowing curve; learning curves || [Slides and notebook](lectures/week05/index.md) |
| 6 | Classification: logistic regression, confusion matrix, precision, recall, ROC | Metal vs insulator classifier | |
| 7 | Decision trees and random forests; feature importance | Steel yield strength from composition | |
| 8 | Comparing models fairly: baselines, hyperparameter search, benchmarks | Matbench experimental band gap leaderboard | |
| 9 | Mid-semester exams | | |
| 10 | Unsupervised learning: k-means, DBSCAN, PCA | Cluster Materials Project compounds; PCA map | |
| 11 | Computer vision I: images as arrays, segmentation by clustering | Segment steel micrographs with k-means | |
| 12 | Neural networks I: neurons, layers, activations, loss, backpropagation | First PyTorch network for formation energy | |
| 13 | Training in practice: learning rate, epochs, early stopping, dropout, retraining | Live training curves while changing one hyperparameter | |
| 14 | Types of networks: CNNs, graph networks for crystals, transfer learning | Pre-trained CNN on steel-surface defects | |
| 15 | ML interatomic potentials and the link to DFT | Relax a structure with MACE-MP or CHGNet and compare with DFT | |
| 16 | Big data, inverse design, generative models, closed-loop labs | Case studies and project presentations | |

## Datasets used

| Dataset | What it gives | Weeks |
|---|---|---|
| [Materials Project](https://next-gen.materialsproject.org) via `mp-api` | DFT band gaps, formation energies, stability and elastic data for about 150,000 compounds | 2, 4, 6, 10 |
| [matminer datasets](https://hackingmaterials.lbl.gov/matminer/dataset_summary.html) | Ready tables such as `matbench_expt_gap`, `matbench_mp_gap` and `matbench_steels` | 1, 3–8, 12–13 |
| [Matbench](https://matbench.materialsproject.org) | Standard train/test tasks with a public leaderboard | 8 |
| UHCS micrograph database | About 1,000 labelled SEM images of ultrahigh-carbon steel | 11 |
| NEU steel surface defect dataset | 1,800 greyscale images in 6 defect classes | 14 |
| MACE-MP, CHGNet and [Matbench Discovery](https://matbench-discovery.materialsproject.org) | Pre-trained universal ML potentials and a leaderboard comparing them with DFT | 15 |
| OQMD, AFLOW, JARVIS-DFT | Other open DFT databases | 2 |
