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
