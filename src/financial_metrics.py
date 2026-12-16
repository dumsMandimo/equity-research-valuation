
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# 1. DEFINE FILE PATHS
# ==========================================

input_path = Path("data/processed/msft_cleaned_prices.csv")

output_path = Path("data/processed/msft_financial_metrics.csv")


# ==========================================
# 2. LOAD PROCESSED DATA
# ==========================================

df = pd.read_csv(input_path)

# Convert Date into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Sort observations chronologically
df = df.sort_values("Date").reset_index(drop=True)

print("\n--- LOADED DATASET ---")
print("Observations:", len(df))
print("Date range:", df["Date"].min(), "to", df["Date"].max())


# ==========================================
# 3. CALCULATE DAILY RETURNS
# ==========================================

df["Daily_Return"] = df["Adj Close"].pct_change(fill_method=None)


# ==========================================
# 4. CALCULATE CUMULATIVE RETURNS
# ==========================================

df["Cumulative_Return"] = (
    (1 + df["Daily_Return"]).cumprod().fillna(1) - 1
)


# ==========================================
# 5. CALCULATE MOVING AVERAGES
# ==========================================

df["MA_50"] = df["Adj Close"].rolling(window=50).mean()

df["MA_200"] = df["Adj Close"].rolling(window=200).mean()


# ==========================================
# 6. CALCULATE DAILY AND ANNUALISED VOLATILITY
# ==========================================

daily_volatility = df["Daily_Return"].std()

annualised_volatility = daily_volatility * np.sqrt(252)



# 7. CALCULATE ANNUALISED RETURN (CAGR)


start_price = df["Adj Close"].iloc[0]

end_price = df["Adj Close"].iloc[-1]

elapsed_days = (df["Date"].iloc[-1] - df["Date"].iloc[0]).days

investment_years = elapsed_days / 365.25

annualised_return = (
    (end_price / start_price) ** (1 / investment_years) - 1
)


# 8. CALCULATE MAXIMUM DRAWDOWN


wealth_index = (1 + df["Daily_Return"]).cumprod().fillna(1)

running_peak = wealth_index.cummax()

drawdown = (wealth_index / running_peak) - 1

df["Drawdown"] = drawdown

maximum_drawdown = drawdown.min()



# 9. GENERATE FINANCIAL METRICS SUMMARY


total_cumulative_return = df["Cumulative_Return"].iloc[-1]

print("\n--- MICROSOFT FINANCIAL METRICS ---")

print(f"Total Cumulative Return: {total_cumulative_return:.2%}")

print(f"Annualised Return (CAGR): {annualised_return:.2%}")

print(f"Daily Volatility: {daily_volatility:.2%}")

print(f"Annualised Volatility: {annualised_volatility:.2%}")

print(f"Maximum Drawdown: {maximum_drawdown:.2%}")



# 10. EXPORT FINANCIAL METRICS DATASET


output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\n--- EXPORT SUMMARY ---")

print("Financial metrics calculated successfully.")

print("Output file:", output_path)

print("Total observations:", len(df))

print("Total columns:", len(df.columns))

print("\nFinancial metrics dataset saved successfully!")
