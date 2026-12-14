# Customer Churn Analysis and Prediction

An end-to-end data analytics project analyzing customer churn in the telecommunications industry using **Python, SQL, Statistical Analysis, Machine Learning, and Power BI**.

The project explores customer behavior, identifies factors associated with churn, evaluates classification models, and presents business insights through an interactive dashboard.

## Project Overview

Customer churn occurs when customers discontinue a company's services. Understanding churn patterns can help businesses identify customers who may need additional retention support.

This project analyzes the IBM Telco Customer Churn dataset to:

- Examine customer demographics, service subscriptions, contracts, and billing patterns.
- Identify factors associated with customer churn.
- Perform statistical hypothesis testing.
- Develop and evaluate machine learning classification models.
- Build an interactive Power BI dashboard.
- Translate analytical findings into business recommendations.

## Dataset

**Dataset:** IBM Telco Customer Churn

- Customer records: 7,043
- Original columns: 21
- Target variable: `Churn`
- Target categories: `Yes` and `No`

The dataset contains customer information, service subscriptions, contract details, billing information, and churn status.

**Source:** [IBM Telco Customer Churn Dataset](https://github.com/IBM/telco-customer-churn-on-icp4d/tree/master/data)

The dataset is sourced from the IBM Telco Customer Churn repository. Check the source repository for applicable dataset license and attribution requirements before redistributing the data.

## Tools and Technologies

| Area | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | MySQL |
| Statistical Analysis | SciPy |
| Machine Learning | Scikit-learn |
| Model Storage | Joblib |
| Business Intelligence | Power BI |
| Development Environment | Jupyter Notebook |

## Project Workflow

1. **Data Understanding:** Inspected the dataset, columns, data types, and target variable.
2. **Data Cleaning:** Handled missing values, converted data types, and checked duplicate customer records.
3. **Exploratory Data Analysis:** Analyzed churn distribution and relationships between churn and customer characteristics.
4. **SQL Analysis:** Used SQL queries to examine churn across contracts, payment methods, internet services, and tenure groups.
5. **Statistical Analysis:** Applied Chi-square tests and Welch's t-tests to examine relationships between customer characteristics and churn.
6. **Machine Learning:** Developed Logistic Regression and Random Forest classification models and evaluated their performance.
7. **Power BI Dashboard:** Created an interactive dashboard with KPI cards, analytical charts, and dropdown slicers.
8. **Business Recommendations:** Translated findings into actionable customer retention recommendations.

## Key Findings

- Overall customer churn rate: **26.54%**.
- Month-to-month contract customers had a churn rate of **42.71%**.
- One-year contract customers had a churn rate of **11.27%**.
- Two-year contract customers had a churn rate of **2.83%**.
- Electronic check users had a churn rate of **45.29%**.
- Fiber optic internet customers had a churn rate of **41.89%**.
- Customers with 0-12 months of tenure had a churn rate of **47.44%**.
- Average tenure was **17.98 months** for churned customers and **37.57 months** for retained customers.

These findings highlight customer groups with higher observed churn rates and areas that may deserve further investigation.

## Statistical Analysis

The project used:

- Chi-square tests to examine associations between churn and contract type, payment method, and internet service.
- Welch's independent two-sample t-tests to compare tenure and monthly charges between churned and retained customers.
- Bonferroni correction to adjust the significance threshold for multiple hypothesis tests.

All five tests remained statistically significant after the correction. Statistical significance indicates association or differences in the observed data; it does not establish causation.

## Machine Learning Model Evaluation

Two classification models were developed using an 80:20 stratified train-test split.

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 73.81% | 76.58% |
| Precision | 50.43% | 55.21% |
| Recall | 78.34% | 62.30% |
| F1-score | 61.36% | 58.54% |

**Model comparison:**

- Logistic Regression achieved higher recall and F1-score.
- Random Forest achieved higher accuracy and precision.
- Logistic Regression may be more suitable when identifying a larger proportion of actual churners is the priority.

The models were evaluated using a classification threshold of 0.50. Their performance represents an experimental evaluation, not a production deployment.

## Power BI Dashboard

The interactive dashboard presents five KPI cards:

- Total Customers
- Churned Customers
- Churn Rate
- Average Monthly Charges
- Churned Monthly Charges

It also includes four interactive dropdown slicers:

- Contract Type
- Payment Method
- Internet Service
- Gender

Six analytical visualizations cover churn distribution, contract performance, payment method, internet service, online security, and contract-level metrics.

### Dashboard Preview

![Customer Churn Analysis Dashboard](Screenshots/customer_churn_dashboard.png)

## Business Recommendations

Based on the analysis:

1. Focus on improving customer retention during the first year.
2. Investigate opportunities to encourage suitable long-term contracts.
3. Review the electronic check payment experience.
4. Investigate customer satisfaction among fiber optic users.
5. Improve awareness and adoption of Online Security and Tech Support services.
6. Review pricing and perceived customer value.

These recommendations are based on observed associations and should be validated before implementation.

## Repository Structure

```text
Customer_Churn_Analysis/
|
|-- Dataset/
|   |-- Telco-Customer-Churn.csv
|   |-- Cleaned/
|       |-- telco_churn_cleaned.csv
|
|-- SQL/
|   |-- 01_churn_overview.sql
|   |-- 02_churn_by_contract.sql
|   |-- 03_churn_by_payment_method.sql
|   |-- 04_churn_by_internet_service.sql
|   |-- 05_churn_by_tenure.sql
|
|-- Python/
|   |-- 01_inspect_data.py
|   |-- 02_clean_data.py
|   |-- 03_eda_analysis.py
|   |-- 04_statistical_analysis.py
|   |-- 05_churn_modeling.py
|   |-- 11_additional_business_insights.py
|
|-- Reports/
|   |-- additional_business_insights.txt
|   |-- churn_by_contract.png
|   |-- churn_by_payment_method.png
|   |-- eda_findings.txt
|   |-- final_business_insights.txt
|   |-- insight_churn_by_online_security.csv
|   |-- insight_churn_by_tech_support.csv
|   |-- insight_churn_by_tenure_group.csv
|   |-- model_comparison.csv
|   |-- model_evaluation_results.txt
|   |-- monthly_charges_by_churn.png
|   |-- sql_findings.txt
|   |-- statistical_test_results.txt
|   |-- tenure_distribution.png
|
|
|-- PowerBI/
|   |-- Customer_Churn_Dashboard.pbip
|   |-- Customer_Churn_Dashboard.Report/
|   |-- Customer_Churn_Dashboard.SemanticModel/
|
|-- Screenshots/
|   |-- customer_churn_dashboard.png
|
|-- Customer_Churn_Analysis.ipynb
|-- requirements.txt
|-- .gitignore
|-- README.md
```

**Note:** Trained `.joblib` model binaries are generated locally by the modeling script and excluded from Git tracking. They are not included in the repository.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Ayush-pardeshi/Customer-Churn-Analysis.git
cd Customer-Churn-Analysis
```

### 2. Create and Activate a Virtual Environment

On Windows:

```cmd
py -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```cmd
python -m pip install -r requirements.txt
```

### 4. Run the Jupyter Notebook

```cmd
python -m notebook
```

Open `Customer_Churn_Analysis.ipynb` in Jupyter Notebook.

### 5. Run Python Analysis Scripts

Run the scripts from the project root in the following order:

```cmd
python Python\01_inspect_data.py
python Python\02_clean_data.py
python Python\03_eda_analysis.py
python Python\04_statistical_analysis.py
python Python\05_churn_modeling.py
python Python\11_additional_business_insights.py
```

### 6. Run SQL Analysis

1. Install and configure MySQL Server and MySQL Workbench.
2. Create the database:

```sql
CREATE DATABASE customer_churn_analysis;
USE customer_churn_analysis;
```

3. Create the `customers` table with the required columns and data types:

```sql
CREATE TABLE customers (
    customerID VARCHAR(20) PRIMARY KEY,
    gender VARCHAR(10),
    SeniorCitizen TINYINT,
    Partner VARCHAR(5),
    Dependents VARCHAR(5),
    tenure INT,
    PhoneService VARCHAR(25),
    MultipleLines VARCHAR(25),
    InternetService VARCHAR(25),
    OnlineSecurity VARCHAR(25),
    OnlineBackup VARCHAR(25),
    DeviceProtection VARCHAR(25),
    TechSupport VARCHAR(25),
    StreamingTV VARCHAR(25),
    StreamingMovies VARCHAR(25),
    Contract VARCHAR(25),
    PaperlessBilling VARCHAR(5),
    PaymentMethod VARCHAR(30),
    MonthlyCharges DECIMAL(10,2),
    TotalCharges DECIMAL(10,2) NULL,
    Churn VARCHAR(5)
);
```

4. Import `Dataset/Cleaned/telco_churn_cleaned.csv` into the `customers` table using MySQL Workbench's Table Data Import Wizard. Map the CSV columns to the corresponding table columns and preserve blank `TotalCharges` values as `NULL`.
5. Execute the five SQL scripts in the `SQL` folder.

The scripts analyze overall churn and churn patterns by contract type, payment method, internet service, and customer tenure.

### 7. Open the Power BI Dashboard

Open `PowerBI/Customer_Churn_Dashboard.pbip` using Power BI Desktop.

If the dataset source path needs updating, configure it to point to the cleaned dataset in `Dataset/Cleaned/` before refreshing the report.

## Limitations

- The analysis uses a single historical customer dataset.
- Statistical associations do not prove causation.
- Model evaluation uses a single stratified train-test split.
- Model performance depends on the classification threshold and evaluation metrics.
- The models have not been deployed in a production environment.
- Findings should be validated with additional customer data before business implementation.

## Author

**Data Analytics Portfolio Project**

This project demonstrates practical skills in data cleaning, exploratory data analysis, SQL querying, statistical testing, machine learning classification, Power BI dashboard development, and business insight generation.