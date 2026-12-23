# Semester project

In a group of 3 to 4, you pick a field, ask one materials question and answer it with open data. The project counts for 15% of the course. All work goes into one Colab notebook that grows from step to step.

## Timeline

| Step | Due | What you hand in | Marks |
|---|---|---|---|
| Set-up | Week 3 | Group names and two ranked fields | 0% |
| 1. Question and data card | Week 5 | One page, plus a notebook that loads the data and plots the target | 2% |
| 2. Honest baseline | Week 10 | Dummy model, one simple model, a justified split and an error table | 3% |
| 3. One improvement | Week 13 | One change made in response to feedback, with an error analysis, and a review of another group's notebook | 4% |
| 4. Research note and talk | Week 16 | Four-page note, final notebook, and an 8-minute talk with questions | 6% |

After steps 1 to 3 you get two comments: one thing to fix and one thing to try. Start your next submission with a three-line change log saying what you did about each.

At steps 2 and 4, 70% of the mark is for the group and 30% is individual, from one or two questions put to each student.

## Rules

- No two groups take the same question.
- Add one twist of your own: a different split, an extra feature, a local material or your own micrographs. Repeating a lecture demo on the same dataset does not count.
- You may propose your own question if it has open data and a clear target.
- A model that fails to beat the baseline can still earn full marks if the test was fair and you explore why.
- AI tools are allowed if you can explain every part of the work.
- Cite the source of every dataset, equation and figure.
- Late work: up to 3 days loses 10%, 4 to 7 days loses 20%, more than a week loses 40%. Work not submitted scores zero.

## Choose a field

### 1. Alloys and mechanical properties

| Starter question | Data |
|---|---|
| Can yield strength of a high-entropy alloy be predicted from composition and test temperature, for papers the model has never seen? | [MPEA dataset](https://github.com/CitrineInformatics/MPEA_dataset), 1,545 records on 630 alloys |
| Does a classifier beat the valence electron rule for BCC or FCC phase? | MPEA dataset |
| Which element properties decide whether an alloy forms a glass? | [`matbench_glass`](https://hackingmaterials.lbl.gov/matminer/dataset_summary.html), 5,680 alloys |

### 2. Functional and energy materials

| Starter question | Data |
|---|---|
| Can a model learn the gap between DFT and measured band gaps, and correct it? | [`expt_gap_kingsbury`](https://hackingmaterials.lbl.gov/matminer/dataset_summary.html), 4,604 entries linked to the Materials Project |
| Can superconducting temperature be predicted for a family left out of training? | [`superconductivity2018`](https://hackingmaterials.lbl.gov/matminer/dataset_summary.html), 16,414 entries |
| Which features separate good thermoelectrics from poor ones? | [`ucsb_thermoelectrics`](https://hackingmaterials.lbl.gov/matminer/dataset_summary.html), 1,093 entries |

### 3. Microstructure and image analysis

| Starter question | Data |
|---|---|
| How few labelled micrographs are enough to identify steel microconstituents? | [UHCS micrographs](https://materialsdata.nist.gov/handle/11256/940), 961 images |
| How well do thresholding and k-means measure phase fraction against a hand count? | UHCS, or your own lab micrographs |
| Does a defect classifier survive noise, blur and poor lighting? | [NEU surface defects](https://faculty.neu.edu.cn/songkc/en/zdylm/263265/list/index.htm), 1,800 images in six classes |

Start with simple texture features and a random forest. Add a neural network only at step 3.

### 4. Processing, performance and service life

| Starter question | Data |
|---|---|
| Does heat treatment or composition matter more for the fatigue strength of steel? | [NIMS fatigue data](https://link.springer.com/article/10.1186/2193-9772-3-8), 437 steels, 25 features |
| Which concrete mix gives the most strength per kilogram of cement? | [UCI concrete](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength), 1,030 tests |
| Can early cycles predict how long a battery will last? | [Battery cycle life](https://arxiv.org/pdf/2101.01885), 124 cells |

### 5. Atomistic simulation with ML potentials

| Starter question | Data |
|---|---|
| How close do a classical and an ML potential come to measured lattice constants and bulk moduli of metals? | Handbook values and the [MACE models](https://github.com/ACEsuit/mace-foundations) |
| Does an ML potential follow Vegard's law for a binary alloy, and where does it deviate? | Structures you build |
| How large is the error in vacancy formation energy? | Published DFT values you collect |

Your step 2 baseline is a classical potential, not a regression model.

### 6. Materials discovery and design

| Starter question | Data |
|---|---|
| How many experiments does a model save when searching for the toughest 3D-printed structure? | [Crossed barrel](https://github.com/PV-Lab/Benchmarking), 600 designs tested three times |
| Is it better to exploit, explore or balance the two? | [Silver nanoparticle and perovskite sets](https://github.com/PV-Lab/Benchmarking) |
| Which stable, lead-free compounds have a band gap suited to solar cells? | [Materials Project](https://next-gen.materialsproject.org) |

## How each step is marked

Each criterion is scored from 1 to 5, and the weighted average is converted to the marks for that step. Scores of 4 and 2 fall between the descriptions.

### Step 1: Question and data card (2%)

| Criterion | Weight | 5 | 3 | 1 |
|---|---|---|---|---|
| Materials question | 40% | One answerable question, and who would use the answer | Clear topic, but the question is broad | A topic with no question |
| Data card | 40% | Source, size, units, licence, how it was measured, two known weaknesses | Source and size, weaknesses missing | Data not loaded or source unclear |
| Plan and clarity | 20% | Target, features, metric and split named, within one page | One of these missing | No workable plan |

### Step 2: Honest baseline (3%)

| Criterion | Weight | 5 | 3 | 1 |
|---|---|---|---|---|
| Fair evaluation | 40% | Split matches the question, no leakage, spread reported | Cross-validated, but the split is not justified | Scored on training data |
| Working baseline | 30% | Dummy and simple model compared in a clean notebook | Both present, notebook needs fixing to run | No baseline |
| Reading the errors | 20% | Names where the model fails and offers a materials reason | Lists the errors only | No error analysis |
| Response to feedback | 10% | Both comments acted on, or declined with a reason | One acted on | Ignored |

### Step 3: One improvement (4%)

| Criterion | Weight | 5 | 3 | 1 |
|---|---|---|---|---|
| A reasoned change | 35% | Change follows from the step 2 errors, with a prediction made first | Sensible change, weak reason | Random model swapping |
| Fair comparison | 30% | Same split and metric as step 2; a result that did not improve is reported plainly | Comparison made, spread missing | Not comparable |
| Materials interpretation | 25% | Links the result to bonding, structure or processing | Partly right | None |
| Peer review given | 10% | Specific, kind and usable | General remarks | Not done |

### Step 4: Research note and talk (6%)

| Criterion | Weight | 5 | 3 | 1 |
|---|---|---|---|---|
| Technical soundness | 30% | Conclusions follow from fair tests, limits stated | Mostly sound, some overclaiming | Conclusions not supported |
| Insight and materials meaning | 25% | Says something a materials engineer could use | Describes results correctly | Restates numbers |
| Reproducibility | 20% | Notebook runs top to bottom and regenerates every figure | Runs with small fixes | Does not run |
| Note and talk | 15% | Clear, on time, sources cited | Understandable, some gaps | Hard to follow |
| Next research step | 10% | A specific next question, with the data it needs | A general idea | None |

### Individual questions

You score 5 if you explain and change the work unaided, 3 if you explain it with prompting, and 1 if you cannot explain your own work. Expect questions such as:

- Why did you split the data this way? What would a random split have hidden?
- Pick one point the model gets badly wrong. Why might that material be different?
- Change this feature or setting. What do you expect to happen before we run it?
- Which part did you do, and what did AI tools do?

## Where to read more

- Wang et al., [Machine Learning for Materials Scientists: An Introductory Guide toward Best Practices](https://perssongroup.lbl.gov/papers/wang_machine_learning_2020.pdf), *Chemistry of Materials*, 2020. Read this before step 2.
- Butler et al., [Machine learning for molecular and materials science](https://doi.org/10.1038/s41586-018-0337-2), *Nature*, 2018.
- Choudhary et al., [Recent advances and applications of deep learning methods in materials science](https://arxiv.org/abs/2110.14820v1), *npj Computational Materials*, 2022.
- Journals to browse for ideas: [npj Computational Materials](https://www.nature.com/npjcompumats/aims), [Integrating Materials and Manufacturing Innovation](https://link.springer.com/journal/40192/aims-and-scope) and [Digital Discovery](https://www.rsc.org/publishing/journals/digital-discovery).
