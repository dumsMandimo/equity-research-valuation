#request Microsoft's historical stock price data
#check whether the download returned data
#save the data as a csv file
#print a confirmation so we know it worked

from pathlib import Path
import yfinance as yf

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR= PROJECT_ROOT / "data" / "raw"

#raw data director
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

#download microsofts historical stock prices
ticker = "MSFT"

print(f"Downloading historical stock data for {ticker}...")

data = yf.download(
    ticker,
    period="5y",
    interval="1d",
    auto_adjust=False,
    progress=False
)

# 5. Handle the column format returned by yfinance
if isinstance(data.columns, __import__("pandas").MultiIndex):
    data.columns = data.columns.get_level_values(0)

# 6. Convert the date index into a regular column
data = data.reset_index()

# 7. Save the data as a CSV file
output_file = RAW_DATA_DIR / "msft_historical_prices.csv"
data.to_csv(output_file, index=False)

# 8. Report the results
print(f"Download successful! {len(data)} rows saved.")
print(f"File location: {output_file}")
print(f"Date range: {data['Date'].min()} to {data['Date'].max()}")
print(f"Columns: {list(data.columns)}")
