
import pandas as pd
from pathlib import Path

# ==========================================
# 1. DEFINE FILE PATHS
# ==========================================

raw_path = Path("data/raw/msft_historical_prices.csv")
processed_path = Path("data/processed/msft_cleaned_prices.csv")


# ==========================================
# 2. LOAD RAW DATA
# ==========================================

df = pd.read_csv(raw_path)

print("\n--- INITIAL DATASET ---")
print(df.head())
print("Dataset dimensions:", df.shape)


# ==========================================
# 3. DATA TYPE CONVERSION
# ==========================================

df["Date"] = pd.to_datetime(df["Date"])

print("\n--- DATA TYPES ---")
print(df.dtypes)


# ==========================================
# 4. SORT DATA CHRONOLOGICALLY
# ==========================================

df = df.sort_values("Date").reset_index(drop=True)


# ==========================================
# 5. DATE RANGE ANALYSIS
# ==========================================

print("\n--- DATE RANGE ---")
print("Start date:", df["Date"].min())
print("End date:", df["Date"].max())


# ==========================================
# 6. MISSING VALUE CHECK
# ==========================================

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

assert df.isnull().sum().sum() == 0, "Missing values detected!"


# ==========================================
# 7. DUPLICATE CHECK
# ==========================================

print("\n--- DUPLICATE RECORDS ---")
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate dates:", df["Date"].duplicated().sum())

assert df["Date"].duplicated().sum() == 0, "Duplicate dates detected!"


# ==========================================
# 8. PRICE VALIDATION
# ==========================================

price_columns = [
    "Open", "High", "Low", "Close", "Adj Close"
]

print("\n--- NON-POSITIVE PRICES ---")
print((df[price_columns] <= 0).sum())

assert (df[price_columns] > 0).all().all(), "Invalid prices detected!"


# ==========================================
# 9. VOLUME VALIDATION
# ==========================================

print("\n--- VOLUME VALIDATION ---")
print("Negative volume:", (df["Volume"] < 0).sum())

assert (df["Volume"] >= 0).all(), "Negative volume detected!"


# ==========================================
# 10. OHLC VALIDATION
# ==========================================

invalid_ohlc = (
    (df["Low"] > df["High"]) |
    (df["Open"] > df["High"]) |
    (df["Open"] < df["Low"]) |
    (df["Close"] > df["High"]) |
    (df["Close"] < df["Low"])
)

print("\n--- OHLC VALIDATION ---")
print("Invalid OHLC records:", invalid_ohlc.sum())

assert not invalid_ohlc.any(), "Invalid OHLC records detected!"


# ==========================================
# 11. CHRONOLOGICAL VALIDATION
# ==========================================

assert df["Date"].is_monotonic_increasing, \
    "Dates are not in chronological order!"


# ==========================================
# 12. EXPORT PROCESSED DATA
# ==========================================

# Create processed directory if it does not exist
processed_path.parent.mkdir(parents=True, exist_ok=True)

# Export cleaned dataset
df.to_csv(processed_path, index=False)


# ==========================================
# 13. FINAL SUMMARY
# ==========================================

print("\n--- DATA PROCESSING SUMMARY ---")
print("Data processing completed successfully.")
print("Output file:", processed_path)
print("Total observations:", len(df))
print("Total columns:", len(df.columns))
print("Date range:", df["Date"].min(), "to", df["Date"].max())
print("Missing values:", df.isnull().sum().sum())
print("Duplicate dates:", df["Date"].duplicated().sum())

print("\nProcessed dataset saved successfully!")

