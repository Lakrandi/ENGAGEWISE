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

The planned technologies include:

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn, XGBoost 
- **Explainable AI:** SHAP
- **Frontend / Dashboard:** Streamlit
- **Data Visualisation:** Plotly
- **Database:** SQLite / PostgreSQL
- **Version Control:** Git and GitHub

## Project Scope

ENGAGEWISE focuses on analysing exported LMS data. It does not currently aim to provide direct LMS integration, automated student messaging or a complete student management system.

The project mainly focuses on data quality, weekly engagement analysis, withdrawal risk prediction and understandable insights for lecturers.

## Project Status

ENGAGEWISE is currently under development as part of an undergraduate Technology Challenge Competition project.

Features and technologies may be updated as the project progresses.

## Project Team

Developed by a team of six undergraduate students as part of the Technology Challenge Competition module at SLTC Research University.

---

*ENGAGEWISE – Making student engagement data easier to understand and use.*