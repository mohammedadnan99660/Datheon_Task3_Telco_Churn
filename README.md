# Task 3: Customer Cohort & Churn Analytics

## Objective
Analyze IBM/Telco customer retention behavior and quantify churn drivers by tenure cohort, contract type, payment method, monthly charges, internet service, and technical support.

## Dataset
- Source: Datheon Telco Customer Churn starter file
- Records: 7,043
- Dataset: `telco_customer_churn.csv`

## Deliverables
- Cohort retention/churn matrix
- Churn analysis report
- Strategic retention recommendations
- Reusable Python analysis notebook

## Key Analysis
- Baseline churn rate
- Tenure cohorts: 0-12, 13-24, 25-36, 37-48, 49-60, 61+ months
- Contract-level churn
- Payment-method churn
- Monthly-charge bands
- Fiber optic + tech support interaction
- High-risk customer segment profiling

## Recommended KPIs
- Total Customers
- Churned Customers
- Churn Rate %
- Average Monthly Charges
- Average Tenure
- Cohort Retention Rate

## Tools
- Python
- Pandas
- Plotly
- Jupyter Notebook
- Power BI Desktop (optional report layer)

## How to Run
```bash
python -m pip install pandas numpy plotly nbformat
jupyter notebook
```

Open `Telco_Churn_Analysis.ipynb` and run all cells.

## Verified Results

- Baseline churn rate: **26.54%**
- Month-to-month contract churn: **42.71%**
- One-year contract churn: **11.27%**
- Two-year contract churn: **2.83%**
- Customers in 0-12 month cohort: **2,186**
- 0-12 month cohort churn: **47.44%**
- Fiber optic customers without Tech Support churn: **49.37%**

## Strategic Recommendations

1. Prioritize month-to-month customers in their first year.
2. Offer Tech Support bundles to Fiber optic customers.
3. Encourage electronic-check customers to move to automatic payment methods.
4. Use targeted save offers for high monthly-charge customers.
5. Review the tenure-contract matrix monthly.

## LinkedIn Project Post

Tag `@Datheon` and include the repository URL:

```text
Completed Task 3 of the Datheon Data Analytics & Power BI Internship.
Analyzed 7,043 telecom customers to measure cohort retention and churn drivers.

Key findings:
- Overall churn: 26.54%
- Month-to-month contract churn: 42.71%
- Fiber optic customers without Tech Support: 49.37% churn

Repository: https://github.com/mohammedadnan99660/Datheon_Task3_Telco_Churn

#DataAnalytics #CustomerChurn #Python #PowerBI @Datheon
```

## Completed Deliverables

- `Telco_Churn_Analysis.ipynb` — reusable Python analysis notebook
- `cohort_retention_matrix.csv` — tenure cohort × contract retention/churn matrix
- `cohort_churn_heatmap.png` — visual churn heatmap
- `churn_probability_test_scores.csv` — held-out-customer churn probabilities
- `Task3_Churn_Analysis_Report.pdf` — executive report with findings and recommendations
- `contract_churn.csv` — contract-level churn analysis
- `payment_churn.csv` — payment-method churn analysis
- `high_risk_segments.csv` — internet service × tech support risk segments
- `generate_task3_artifacts.py` — reproducible report and model generation script

## Churn Probability Model

A logistic regression model was trained on 75% of customers and evaluated on 25% held-out customers.

- Model accuracy: **78.8%**
- ROC-AUC: **0.840**
- Baseline churn rate: **26.54%**

The model uses tenure, monthly charges, contract, payment method, internet service, tech support, online security, partner, and dependent status.
