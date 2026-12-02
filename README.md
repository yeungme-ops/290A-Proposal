# Detecting malaria-infected red blood cells from thin-smear images

## 1. Question

**Can a small convolutional neural network, given 64×64 pixel images of single red blood cells, predict whether a cell is infected with malaria better than a logistic regression on color-histogram features, measured by the recall of infected cells at 95% specificity on held-out patients?**

## 2. Motivation

Malaria caused an estimated 282 million cases and 610,000 deaths in 2024, about 95% of them in the WHO African Region ([WHO World Malaria Report 2025](https://www.who.int/teams/global-malaria-programme/reports/world-malaria-report-2025)). The standard diagnosis is a microscopist counting parasites in a stained blood smear, which is slow, varies between readers, and needs trained staff who are scarce where malaria is most common. Classifying single cells is the building block of automatic parasite counting (infected cells divided by all cells). The scientific question is how much of the signal is simple stain color, which a basic model can read, and how much needs shape and texture, which a network can learn. The answer is useful to groups building screening tools and to the clinics that could use them.

## 3. Data

| | |
|---|---|
| **Source** | [Cell Images for Detecting Malaria (Kaggle)](https://www.kaggle.com/datasets/iarunava/cell-images-for-detecting-malaria), a copy of the NIH National Library of Medicine dataset ([NLM page](https://lhncbc.nlm.nih.gov/LHC-downloads/dataset.html)). Paper: Rajaraman et al. (2018), [PeerJ 6:e4568](https://doi.org/10.7717/peerj.4568) |
| **Access** | Public, no application. `python get_data.py` downloads it with `kagglehub` (it may ask for a free Kaggle login). Images are not committed to this repo |
| **Size** | 27,558 PNG images, 13,779 per class, about 337 MiB |
| **Time span** | Slides photographed in 2015 (the dates are in the file names) |
| **Inputs** | RGB pixels of one automatically segmented red blood cell. Sizes vary, so images are resized to 64×64 |
| **Target** | Folder name, `Parasitized` or `Uninfected`, labeled by an expert slide reader at the Mahidol-Oxford Tropical Medicine Research Unit, Bangkok |
| **Patients** | Giemsa-stained thin smears from 150 *P. falciparum*-infected and 50 healthy patients (Chittagong Medical College Hospital, Bangladesh). Uninfected cells come from healthy patients and from infected patients' slides. The patient code is part of each file name and is used only to split the data, never as a feature |
| **License** | NIH data; the paper carries a Creative Commons Public Domain Dedication (check the Kaggle page for the dataset license) |

## 4. The ML task

One sample is one cell image. The input is a 64×64×3 pixel array and the output is infected (1) or uninfected (0), so this is binary classification. The classes are 50/50 by construction, far more balanced than real blood, so precision would depend on that mix. Sensitivity and specificity do not, which is why the metric uses them.

## 5. Approach

- **Baselines:** (a) always predict the majority class (50% accuracy); (b) logistic regression on 16-bin color histograms per channel (48 features), which only sees stain color.
- **Model:** a small CNN (three convolution blocks) trained from scratch in PyTorch. Stretch goal: fine-tune a pretrained ResNet-18 for comparison.
- **Split:** 70% train, 15% validation, 15% test, split **by patient code** (`GroupShuffleSplit`, fixed seed). Cells from one patient share a slide, stain and lighting, so a random split by cell would leak information into the test set. Settings are tuned on validation, and the test set is scored once.
- **Metric:** recall of infected cells at 95% specificity (the threshold is set on validation), with ROC-AUC as a second number and a bootstrap over patients for the interval. Training and validation loss curves will show overfitting.

## 6. Data check

[`data_check.ipynb`](data_check.ipynb) loads every image, parses the patient code from the file name, and checks labels, sizes and unreadable files. Run it and paste the table printed by its last cell here:

| Check | Result |
|---|---|
| Images loaded | ___ |
| Unreadable images / names without a patient code | ___ |
| Unique patient codes (with both classes) | ___ |
| Image width, min / median / max | ___ |

The classes are balanced by design (13,779 each). Sample cells from each class:

![Sample parasitized and uninfected cells](figures/data_check.png)

## 7. Risks

| Risk | Fallback |
|---|---|
| Stain color alone may separate the classes, leaving little for the CNN to add | Report that as the finding, and study the cells the color baseline gets wrong |
| Some file names may not give a patient code | Group by source photo (the `IMG_date_time` part of the name) instead |
| Clean, segmented cells from one hospital, one parasite species and one camera, so results will not carry over to real smears | State this plainly; no claim of clinical use |
| Training time on a laptop | Use 32×32 images, or 5,000 cells per class |
| The CNN does not work in time | Smaller version: hand-made color and texture features with gradient boosting, same split and metric |

## 8. Timeline (10 weeks of 290B)

| Week | Milestone |
|---|---|
| 1 | Data pipeline and patient split |
| 2 | Color-histogram baseline and EDA plots |
| 3 | First CNN trained, with loss curves |
| 4 | Tune the CNN on validation |
| 5 | Error analysis; check for shortcuts such as stain color or background |
| 6 | Pretrained ResNet-18 comparison (stretch) |
| 7 | 95%-specificity threshold and bootstrap intervals |
| 8 | One-command `main.py`, environment file, README |
| 9 | Video and write-up |
| 10 | Buffer and final submission |
