import yfinance as yf
from datetime import datetime, timedelta

def fetch_nifty_data(filename="nifty_5_years.csv"):
    """
    Fetches the last 5 years of Nifty 50 data and saves it to a CSV file.
    """
    ticker_symbol = "^NSEI"
    end_date = datetime.now()
    start_date = end_date - timedelta(days=5*365)
    data = yf.download(ticker_symbol, start=start_date, end=end_date)
    data.to_csv(filename)
    print(f"Data downloaded and saved to {filename}")

if __name__ == "__main__":
    fetch_nifty_data()
