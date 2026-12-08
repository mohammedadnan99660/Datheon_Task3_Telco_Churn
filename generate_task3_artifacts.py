from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parent
DATA = Path(r"C:\Users\DELL\Downloads\telco_customer_churn.csv")

df = pd.read_csv(DATA, encoding="latin1")
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0})

df["TenureCohort"] = pd.cut(
    df["tenure"],
    [-1, 12, 24, 36, 48, 60, float("inf")],
    labels=["0-12", "13-24", "25-36", "37-48", "49-60", "61+"],
)

features = [
    "tenure", "MonthlyCharges", "Contract", "PaymentMethod",
    "InternetService", "TechSupport", "OnlineSecurity", "Partner", "Dependents"
]
categorical = [
    "Contract", "PaymentMethod", "InternetService", "TechSupport",
    "OnlineSecurity", "Partner", "Dependents"
]
numeric = ["tenure", "MonthlyCharges"]

X = df[features]
y = df["ChurnFlag"]
preprocessor = ColumnTransformer([
    ("category", OneHotEncoder(handle_unknown="ignore"), categorical),
    ("number", "passthrough", numeric),
])
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000)),
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
model.fit(X_train, y_train)
probability = model.predict_proba(X_test)[:, 1]
prediction = model.predict(X_test)

risk = pd.DataFrame({
    "customerID": df.loc[X_test.index, "customerID"].values,
    "Tenure": df.loc[X_test.index, "tenure"].values,
    "Contract": df.loc[X_test.index, "Contract"].values,
    "PaymentMethod": df.loc[X_test.index, "PaymentMethod"].values,
    "InternetService": df.loc[X_test.index, "InternetService"].values,
    "TechSupport": df.loc[X_test.index, "TechSupport"].values,
    "MonthlyCharges": df.loc[X_test.index, "MonthlyCharges"].values,
    "ActualChurn": df.loc[X_test.index, "ChurnFlag"].values,
    "ChurnProbability": probability,
}).sort_values("ChurnProbability", ascending=False)
risk.to_csv(ROOT / "churn_probability_test_scores.csv", index=False)

cohort = pd.read_csv(ROOT / "cohort_retention_matrix.csv")
contract = pd.read_csv(ROOT / "contract_churn.csv")
payment = pd.read_csv(ROOT / "payment_churn.csv")
segments = pd.read_csv(ROOT / "high_risk_segments.csv")

accuracy = accuracy_score(y_test, prediction)
auc = roc_auc_score(y_test, probability)
baseline = df["ChurnFlag"].mean()
month_to_month = df.loc[df["Contract"] == "Month-to-month", "ChurnFlag"].mean()

heatmap_path = ROOT / "cohort_churn_heatmap.png"
report_path = ROOT / "Task3_Churn_Analysis_Report.pdf"

with PdfPages(report_path) as pdf:
    fig = plt.figure(figsize=(11.7, 8.3))
    fig.text(0.07, 0.92, "Customer Cohort & Churn Analytics", fontsize=22, fontweight="bold")
    fig.text(0.07, 0.86, "Datheon Task 3 - Executive Analysis Report", fontsize=14)
    fig.text(0.07, 0.78, "Dataset: 7,043 telecom/SaaS customers", fontsize=12)
    fig.text(0.07, 0.72, f"Baseline churn rate: {baseline:.2%}", fontsize=14, fontweight="bold")
    fig.text(0.07, 0.66, f"Month-to-month churn: {month_to_month:.2%}", fontsize=12)
    fig.text(0.07, 0.62, f"Model accuracy: {accuracy:.1%} | ROC-AUC: {auc:.3f}", fontsize=11)

    fig.text(0.07, 0.52, "Key Findings", fontsize=14, fontweight="bold")
    fig.text(0.09, 0.48, "1. 0-12 month customers have the highest retention risk.", fontsize=11)
    fig.text(0.09, 0.44, "2. Month-to-month customers churn far more than two-year customers.", fontsize=11)
    fig.text(0.09, 0.40, "3. Fiber optic users without Tech Support are the highest-risk service segment.", fontsize=11)
    fig.text(0.09, 0.36, "4. Electronic-check users require targeted payment migration campaigns.", fontsize=11)
    fig.text(0.09, 0.32, "5. Improve onboarding and contract conversion in the first year.", fontsize=11)

    fig.text(0.07, 0.20, "Strategic Actions", fontsize=14, fontweight="bold")
    fig.text(0.09, 0.16, "Offer Tech Support bundles, 90-day onboarding outreach, and annual contract incentives.", fontsize=11)
    fig.text(0.09, 0.13, "Use automatic-payment rewards and risk-based save offers for the top decile.", fontsize=11)
    fig.text(0.07, 0.05, "Source: IBM/Telco customer churn dataset", fontsize=9)
    fig.set_facecolor("white")
    plt.axis("off")
    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)

    if heatmap_path.exists():
        image = plt.imread(heatmap_path)
        fig = plt.figure(figsize=(11.7, 8.3))
        fig.text(0.06, 0.94, "Cohort Retention Matrix", fontsize=18, fontweight="bold")
        plt.imshow(image)
        plt.axis("off")
        pdf.savefig(fig, bbox_inches="tight")
        plt.close(fig)

    top_segments = segments.sort_values("ChurnRate", ascending=False).head(8)
    fig = plt.figure(figsize=(11.7, 8.3))
    fig.text(0.07, 0.92, "High-Risk Service Segments", fontsize=18, fontweight="bold")
    table_rows = [
        [r["InternetService"], r["TechSupport"], f'{int(r["Customers"]):,}', f'{r["ChurnRate"]:.2%}']
        for _, r in top_segments.iterrows()
    ]
    ax = fig.add_axes([0.08, 0.25, 0.84, 0.55])
    ax.axis("off")
    table = ax.table(
        cellText=table_rows,
        colLabels=["Internet Service", "Tech Support", "Customers", "Churn Rate"],
        loc="center",
        cellLoc="left",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.8)
    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)

print(f"Baseline: {baseline:.2%}")
print(f"Accuracy: {accuracy:.1%}")
print(f"ROC-AUC: {auc:.3f}")
print(f"Generated: {report_path}")
