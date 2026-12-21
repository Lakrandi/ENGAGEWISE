# ENGAGEWISE

### Reliable, Context-Aware Learning Analytics

## About the Project

ENGAGEWISE is a learning analytics tool designed to help lecturers understand student engagement and identify learners who may be at risk of withdrawing from their courses.

The system uses exported data from Learning Management Systems (LMS) to analyse student activity and identify engagement patterns. It also checks the quality of the available data and considers which activities are offered in each course before generating risk predictions.

If there is not enough reliable data, ENGAGEWISE will show the reason instead of providing an unsupported prediction.

## Problem Statement

Many LMS platforms collect student activity data, but it can be difficult for lecturers to understand student engagement and identify learners who may be at risk of withdrawing. Data from different LMS platforms may also have different formats, missing values and unavailable activity information. This can affect the reliability of the analysis and predictions.

There is a need for a simple tool that can organise LMS data, check its quality and provide useful insights into student engagement and potential withdrawal risks.

## Project Objectives

- To collect and process student activity data from LMS exports.
- To organise data from different sources into a common format.
- To identify missing, incomplete and unavailable data.
- To analyse weekly student engagement patterns.
- To identify potential student withdrawal risks using machine learning.
- To provide clear and understandable insights to lecturers.
- To avoid generating predictions when there is not enough reliable data.

## Key Features

- **CSV Data Upload:** Upload student activity data exported from LMS platforms.
- **Data Mapping:** Map different LMS data columns into a common format.
- **Data Validation:** Check missing values, incorrect data and data quality issues.
- **Weekly Engagement Analysis:** Analyse student activity and engagement patterns over time.
- **Withdrawal Risk Prediction:** Estimate potential withdrawal risk using machine learning.
- **Prediction Explanations:** Show the main factors behind the predictions.
- **Lecturer Dashboard:** Display student engagement information and risk insights.
- **Evidence Checking:** Withhold predictions when the available data is insufficient or unsuitable.
- **Basic Follow-up:** Allow authorised staff to record simple follow-up activities.

## Target Users

- Administrators / Data Coordinators
- Lecturers / Instructors
- Student Support Officers
- Researchers / Evaluators

## Dataset

The project uses the Open University Learning Analytics Dataset (OULAD) for data exploration, model development and evaluation.

The dataset contains information about students, courses, assessments and virtual learning environment (VLE) interactions.

Other compatible LMS-exported datasets may also be considered during development.

## Technology Stack

The planned and active technologies include:

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn, XGBoost
- **Explainable AI:** Feature drivers / model importances (SHAP optional during integration)
- **Frontend / Dashboard:** Web app UI (aligned with Figma / `IX-5`; Streamlit noted only as an early prototype option)
- **Data Visualisation:** Plotly / charting components
- **Database:** SQLite / PostgreSQL
- **Version Control:** Git and GitHub

## Project Scope

ENGAGEWISE focuses on analysing exported LMS data. It does not currently aim to provide direct LMS integration, automated student messaging or a complete student management system.

The project mainly focuses on data quality, weekly engagement analysis, withdrawal risk prediction and understandable insights for lecturers.

## Project Status

ENGAGEWISE is currently under development as part of a six-member undergraduate Technology Challenge Competition project at SLTC Research University.

Features, schemas, and technologies are updated as `IX-4` and `IX-5` progress.

## Model Evaluation Summary (Week 6 Baseline & Extensions)

### Multi-Cutoff Comparison (`ddd_2014j`, Logistic Regression)
- **Week 4** (1,463 active, 21.0% withdrawn): ROC-AUC `0.740`, PR-AUC `0.381`, Recall `0.820`, Precision `0.347`, F1 `0.488`
- **Week 6** (1,448 active, 20.2% withdrawn): ROC-AUC `0.761`, PR-AUC `0.403`, Recall `0.690`, Precision `0.360`, F1 `0.473`
- **Week 8** (1,417 active, 18.4% withdrawn): ROC-AUC `0.768`, PR-AUC `0.356`, Recall `0.769`, Precision `0.331`, F1 `0.462`

Takeaway: ROC-AUC rises across cut-offs, while **Week 6** hits the strongest PR-AUC (`0.403`) for balancing early intervention and signal quality.

### Cross-Course Generalization (Week 6, Logistic Regression)
- **Train `ddd_2014j` -> Test `bbb_2013b`** (1,504 active): ROC-AUC `0.635`, PR-AUC `0.226`, Recall `0.942`, Precision `0.183`, F1 `0.306`
- **Train `ddd_2014j` -> Test `fff_2013b`** (1,432 active): ROC-AUC `0.668`, PR-AUC `0.285`, Recall `0.559`, Precision `0.257`, F1 `0.352`
- **Combined 3 Cohorts (80/20 split)** (877 test): ROC-AUC `0.665`, PR-AUC `0.287`, Recall `0.562`, Precision `0.273`, F1 `0.368`

Takeaway: Generalization drops outside `ddd_2014j`, supporting course/cohort-aware context and evidence gating in ENGAGEWISE rather than relying on a single uncalibrated global model.

---

*ENGAGEWISE – Making student engagement data easier to understand and use.*