---
document_id: LH-CRS-014
title: Advanced Machine Learning — Detailed Syllabus
category: courses
doc_type: syllabus
audience: learner
access_level: public
version: "3.0"
status: current
effective_date: 2026-01-01
owner: Academic Operations
course_code: AML-301
---

# Advanced Machine Learning — Detailed Syllabus

This is the week-by-week syllabus for AML-301, which runs for **14 weeks** with two 2-hour live sessions a week (28 sessions). It applies to all cohorts starting from January 2026, when the content of the retired MLF-201 course was merged in. For prerequisites, format and instructors, see the [course page](advanced-machine-learning.md); for grading, see the [AML-301 Assessment Guide](advanced-machine-learning-assessment-guide.md).

Session numbers below refer to the order of live sessions in your batch. Weekday and weekend batches cover the same sessions in the same weeks.

## Module 1 — Foundations of Statistical Learning (Weeks 1–2, Sessions 1–4)

### 1.1 How models generalise

- Training error versus generalisation error
- The bias–variance trade-off, illustrated with polynomial regression
- Underfitting and overfitting in practice
- Learning curves and what they reveal

### 1.2 Evaluating models honestly

- Train, validation and test splits
- k-fold and stratified cross-validation
- Time-based splits for data with a time order
- Data leakage: common sources and how to detect them

### 1.3 Supervised learning refresher

- Framing a problem as regression or classification
- Baselines: why every project needs a "dumb" model first
- Setting up a reproducible project in LearnHub Labs

**Assignment 1** (released week 1, due end of week 2): build a leakage-free evaluation set-up for a housing-price dataset and compare three baselines.

## Module 2 — Linear Models and Feature Engineering (Weeks 3–4, Sessions 5–8)

### 2.1 Linear and logistic regression

- Least squares and maximum likelihood, intuitively
- Interpreting coefficients, and when not to
- Logistic regression and decision thresholds

### 2.2 Regularisation

- Ridge, lasso and elastic net
- Choosing regularisation strength with cross-validation
- Regularisation as feature selection

### 2.3 Feature engineering

- Scaling and transforming numerical features
- Encoding categorical features: one-hot, target and frequency encoding
- Handling missing values and missingness indicators
- Interaction and date-time features
- Building preprocessing pipelines so the same steps apply at training and prediction time

**Assignment 2** (due end of week 4): a credit-default model with a documented feature pipeline.

## Module 3 — Tree-Based Models and Ensembles (Weeks 5–6, Sessions 9–12)

### 3.1 Decision trees

- How trees split, and impurity measures
- Depth, pruning and minimum leaf size

### 3.2 Ensembles

- Bagging and random forests
- Gradient boosting: the core idea and key hyperparameters
- Early stopping and learning-rate trade-offs
- Feature importance and its limits; permutation importance

### 3.3 Imbalanced data

- Why accuracy misleads on rare events
- Class weights, resampling and threshold tuning
- Precision–recall curves and choosing an operating point

**Assignment 3** (due end of week 6): fraud detection on an imbalanced synthetic dataset, with a justified choice of threshold.

## Module 4 — Unsupervised Learning (Weeks 7–8, Sessions 13–16)

### 4.1 Clustering

- k-means and choosing the number of clusters
- Hierarchical clustering and dendrograms
- Density-based clustering (DBSCAN) for irregular shapes
- Evaluating clusters without labels, and with domain experts

### 4.2 Dimensionality reduction

- Principal component analysis (PCA) and explained variance
- Non-linear embeddings for visualisation (t-SNE, UMAP) and their pitfalls
- Using reduced dimensions as features

### 4.3 Anomaly detection

- Isolation forests
- Distance- and density-based approaches
- Turning anomaly scores into alerts people will trust

**Assignment 4** (due end of week 8): customer segmentation for a subscription business, presented as a one-page memo for a marketing team.

## Module 5 — Neural Networks (Weeks 9–10, Sessions 17–20)

Taught by guest instructor [Ananya Mehta](../faculty/ananya-mehta.md) in both batches.

### 5.1 From linear models to networks

- Neurons, layers and activation functions
- Loss functions and gradient descent
- Backpropagation, intuitively and with a small worked example

### 5.2 Training networks with PyTorch

- Tensors, datasets and data loaders
- Training loops, optimisers and learning-rate schedules
- Regularisation: dropout, weight decay and early stopping
- Using GPU workspaces in LearnHub Labs

### 5.3 Architectures in brief

- Convolutional networks for images
- Embeddings for categorical and text data
- When a neural network is – and is not – the right tool for tabular data

**Assignment 5** (due end of week 10): an image classifier trained on a small dataset, compared against a gradient-boosting baseline on extracted features.

## Module 6 — Evaluation, Fairness and Experiment Tracking (Week 11, Sessions 21–22)

### 6.1 Beyond a single metric

- Calibration and reliability diagrams
- Slicing performance by segment
- Cost-sensitive evaluation

### 6.2 Fairness checks

- Group fairness metrics and their trade-offs
- Documenting limitations with model cards

### 6.3 Experiment tracking

- Logging parameters, metrics and artefacts
- Comparing runs and reproducing results

**Assignment 6** (released week 10, due end of week 11): a model card and fairness review for the Assignment 2 credit model.

The capstone proposal is also due at the end of week 11.

## Module 7 — Production ML and Capstone (Weeks 12–14, Sessions 23–28)

### 7.1 Deploying a model as an API (Week 12)

- Packaging a trained pipeline
- Serving predictions through a REST API
- Input validation and versioning

### 7.2 Monitoring (Week 13)

- Data drift and prediction drift
- Performance monitoring when labels arrive late
- Rollback plans and retraining triggers

### 7.3 Capstone project (Weeks 12–14)

- Checkpoint 1 with a mentor in week 12, checkpoint 2 in week 13
- Final submission at the end of week 14: repository, written report and a deployed prediction API
- Capstones are evaluated by a mentor and an instructor against the rubric in the [AML-301 Assessment Guide](advanced-machine-learning-assessment-guide.md)

Sessions 27 and 28 in week 14 are review sessions. The proctored final assessment opens at the start of week 14; see the [Examination Rules](../exams/examination-rules.md).

## Tools used throughout

Python, pandas, scikit-learn, a gradient-boosting library, PyTorch, an experiment-tracking tool and FastAPI – all pre-installed in LearnHub Labs. Nothing needs to be installed on your computer.
