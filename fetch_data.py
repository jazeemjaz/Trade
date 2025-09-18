import yfinance as yf

def fetch_data(ticker, period, interval, filename="nifty_5_years.csv"):
    """
    Fetches historical market data and saves it to a CSV file.
    """
    data = yf.download(ticker, period=period, interval=interval)
    data.to_csv(filename)
    print(f"Data for {ticker} downloaded and saved to {filename}")

if __name__ == "__main__":
    # Example of how to run this directly
    # This part will not be used by main.py
    fetch_data(ticker="^NSEI", period="5y", interval="1d")
