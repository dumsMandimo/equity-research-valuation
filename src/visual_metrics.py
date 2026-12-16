import pandas as pd  
import matplotlib.pyplot as plt 
from pathlib import Path 

#1. file paths 

input_path = Path("data/processed/msft_financial_metrics.csv")
output_path = Path("reports/figures")

#2. load financial data
df = pd.read_csv(input_path)

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")

output_path.mkdir(parents=True, exist_ok=True)

plt.figure(figsize=(12, 6))

plt.plot(df["Date"], df["Adj Close"], label="Adjusted Share Price")

plt.title("Microsoft Historical Share Price (2021–2026)")
plt.xlabel("Date")
plt.ylabel("Share Price (USD)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout() 

plt.savefig(output_path / "historical_share_price.png", dpi=300)
plt.show()
plt.close()


# 4. MOVING AVERAGES
plt.figure(figsize=(12, 6))

plt.plot(df["Date"], df["Adj Close"], label="Adjusted Share Price", alpha=0.5)
plt.plot(df["Date"], df["MA_50"], label="50-Day Moving Average")
plt.plot(df["Date"], df["MA_200"], label="200-Day Moving Average")

plt.title("Microsoft Share Price and Moving Averages")
plt.xlabel("Date")
plt.ylabel("Share Price (USD)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
 
plt.savefig(output_path / "moving_averages.png", dpi=300)
plt.show()
plt.close()


# 5. CUMULATIVE RETURNS
plt.figure(figsize=(12, 6))

plt.plot(df["Date"], df["Cumulative_Return"] * 100)

plt.title("Microsoft Cumulative Adjusted-Price Return")
plt.xlabel("Date")
plt.ylabel("Cumulative Return (%)")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(output_path / "cumulative_returns.png", dpi=300)
plt.show()
plt.close()


# 6. DRAWDOWN
plt.figure(figsize=(12, 6))

plt.plot(df["Date"], df["Drawdown"] * 100)

plt.title("Microsoft Historical Drawdown")
plt.xlabel("Date")
plt.ylabel("Drawdown (%)")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(output_path / "drawdown.png", dpi=300)
plt.show()
plt.close()


# 7. COMPLETION MESSAGE
print("\n--- VISUALISATION SUMMARY ---")
print("All four charts generated successfully.")
print("Charts saved in:", output_path)
