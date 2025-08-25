📊 Credit Loan EDA Project
📌 Overview

This project performs Exploratory Data Analysis (EDA) on a credit loan dataset to uncover patterns that can help loan providers make better decisions.

Loan companies often face two major challenges:

❌ Approving loans for applicants likely to default → financial loss.

❌ Rejecting loans for applicants likely to repay → business loss.

By analyzing the dataset, we aim to identify key factors affecting loan repayment and provide insights to reduce risks in loan approvals.

🎯 Objectives

Import and clean the dataset (application_train.csv).

Perform univariate, bivariate, and multivariate analysis.

Handle missing values, incorrect datatypes, and outliers.

Study relationships between applicant details and loan default.

Generate business insights to support better loan approval strategies.

🛠️ Project Workflow

Import Dataset – Load application_train.csv.

Data Inspection & Cleaning

Handle missing values

Validate & fix datatypes

Treat outliers

Bin continuous variables

Univariate Analysis

Distribution plots (age, income, loan amount, etc.)

Count plots for categorical features (gender, occupation, etc.)

Bivariate Analysis

Relationship of default with income, education, employment, etc.

Multivariate Analysis

Correlation heatmap

Feature interactions

Data Transformation

Encoding categorical features

Scaling/normalization if needed

Insights & Recommendations

🛠️ Tech Stack

Language: Python

Libraries: Pandas, NumPy, Matplotlib, Seaborn, Plotly

Environment: Jupyter Notebook

📊 Key Insights (Expected)

Income, employment type, and credit history strongly affect default risk.

Applicants with stable jobs & higher income are more likely to repay.

Younger applicants with no credit history show higher default tendencies.

🚀 How to Run

Clone this repo:

git clone https://github.com/akhilinfinity/Credit-EDA.git
cd Credit-EDA


Install dependencies:

pip install -r requirements.txt


Open Jupyter Notebook and run credit_eda.ipynb.

📌 Future Work

Apply Machine Learning models for loan default prediction.

Build a dashboard (Streamlit/Power BI) for visualization.

🙌 Acknowledgements

Dataset sourced from Kaggle
.
