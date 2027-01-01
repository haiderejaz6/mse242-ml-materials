# Labs

There is one 3-hour lab in every teaching week. The lectures explain an idea, and the lab is where you make it work on real materials data. Labs start in week 1. There is no lab in week 9 (mid-semester exams).

| Lab | Week | What you do | Notebook |
|---|---|---|---|
| 1 | 1 | Question a table of 4,604 band gaps, then predict gaps with chemistry alone | [Meet the data](labs/Lab01_Meet_the_data.ipynb) |
| 2 | 2 | Find the faults in a database export, and query the Materials Project | [Clean a database export](labs/Lab02_Clean_a_database_export.ipynb) |
| 3 | 3 | Write your own features and nearest-neighbour model. Project set-up | [Build features and find neighbours](labs/Lab03_Build_features_and_find_neighbours.ipynb) |
| 4 | 4 | Fit bulk moduli with a line and with several features, and read the residuals | Posted before the lab |
| 5 | 5 | Cross-validation, ridge and lasso on a small dataset. Project data card | Posted before the lab |
| 6 | 6 | Metal or non-metal: choose a threshold for a real decision | Posted before the lab |
| 7 | 7 | Trees and forests for the strength of steels | Posted before the lab |
| 8 | 8 | A fair contest: one steel dataset, one hidden test set | Posted before the lab |
| 10 | 10 | Clusters and maps of compounds. Project baseline | Posted before the lab |
| 11 | 11 | Measure phase fractions in micrographs | Posted before the lab |
| 12 | 12 | Your first neural network in PyTorch | Posted before the lab |
| 13 | 13 | Break and repair the training of a network. Project improvement and peer review | Posted before the lab |
| 14 | 14 | Recognise steel surface defects with a convolutional network | Posted before the lab |
| 15 | 15 | Energy and volume curves with a machine-learned potential | Posted before the lab |
| 16 | 16 | Project talks | |

## How a lab works

1. Open the notebook page, click the rocket icon at the top and choose **Colab**. Then choose *File > Save a copy in Drive*.
2. Type the last three digits of your registration number where the notebook asks for it. Your numbers will differ from your partner's numbers.
3. Work in pairs, but each of you fills and submits a notebook.
4. Fill every blank marked `____`. A cell with a blank stops with an error until you fill it.
5. Cells that start with `# check` tell you if you are on track. If a check fails, read its hint before you ask.
6. Write the *Your answer* cells in your own words and with your own numbers.
7. Before you submit, choose *Runtime > Restart and run all*. Submit on the LMS.

You may use an AI tool to help you understand code, but you must be able to explain every line that you hand in.

The lab has its own marks, separate from the quizzes, exams, assignments and project.

## Before each lab

| Lab | Bring |
|---|---|
| 1 | A Google account that works |
| 2 | A free [Materials Project](https://next-gen.materialsproject.org/api) account and your API key |
| 3 | Your best error from Lab 1, and an idea of who will be in your project group |

## Data files

The first labs read these files from the course site, so there is nothing to install.

| File | What it holds | Source |
|---|---|---|
| [`band_gaps.csv`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/labs/data/band_gaps.csv) | 4,604 formulas with band gaps | Zhuo et al. 2018, through Matbench. The zeros come from DFT |
| [`elastic_raw.csv`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/labs/data/elastic_raw.csv) | Bulk and shear moduli from DFT. **Faults were planted for Lab 2**, so do not use it elsewhere | de Jong et al. 2015, through matminer |
| [`elements.csv`](https://github.com/haiderejaz6/mse242-ml-materials/blob/main/labs/data/elements.csv) | Six properties of 81 elements | Magpie tables (Ward et al. 2016), through matminer |
