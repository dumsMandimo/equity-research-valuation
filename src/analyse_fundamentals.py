
import pandas as pd
from pathlib import Path

# 1. DEFINE FILE PATHS
input_path = Path("data/raw/msft_income_statement.csv")
output_path = Path("data/processed/msft_fundamental_metrics.csv")

# 2. LOAD INCOME STATEMENT DATA
df = pd.read_csv(input_path)

# Arrange years from oldest to newest
df = df.sort_values("Fiscal_Year").reset_index(drop=True)

print("\n--- MICROSOFT INCOME STATEMENT ---")
print(df.to_string(index=False))

# 3. CALCULATE REVENUE GROWTH
df["Revenue_Growth"] = (
    df["Revenue"].pct_change(fill_method=None) * 100
)

# 4. CALCULATE OPERATING EXPENSES
df["Total_Operating_Expenses"] = (
    df["R_and_D"]
    + df["Sales_and_Marketing"]
    + df["General_and_Administrative"]
)

# 5. CALCULATE PROFIT MARGINS
df["Gross_Profit_Margin"] = (
    df["Gross_Profit"] / df["Revenue"] * 100
)

df["Operating_Profit_Margin"] = (
    df["Operating_Income"] / df["Revenue"] * 100
)

df["Net_Profit_Margin"] = (
    df["Net_Income"] / df["Revenue"] * 100
)

# 6. CALCULATE NET INCOME GROWTH
df["Net_Income_Growth"] = (
    df["Net_Income"].pct_change(fill_method=None) * 100
)

# 7. CALCULATE EFFECTIVE TAX RATE
df["Effective_Tax_Rate"] = (
    df["Income_Tax_Expense"]
    / df["Income_Before_Taxes"] * 100
)

# 8. DISPLAY KEY FINANCIAL METRICS
metric_columns = [
    "Fiscal_Year",
    "Revenue_Growth",
    "Gross_Profit_Margin",
    "Operating_Profit_Margin",
    "Net_Profit_Margin",
    "Net_Income_Growth",
    "Effective_Tax_Rate"
]

print("\n--- MICROSOFT FUNDAMENTAL METRICS ---")

print(
    df[metric_columns].round(2).to_string(index=False)
)

# 9. EXPORT PROCESSED DATA
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

print("\n--- ANALYSIS SUMMARY ---")
print("Fundamental analysis completed successfully.")
print("Output file:", output_path)
print("Financial years analysed:", len(df))
print("Total columns:", len(df.columns))
