import os
from fetch_data import fetch_nifty_data
from eda import main as run_eda
from strategy import main as run_strategy
from backtest import main as run_backtest

def main():
    """
    Main entry point for the trading analysis system.
    """
    data_file = "nifty_5_years.csv"

    # Step 1: Fetch data if it doesn't exist
    if not os.path.exists(data_file):
        print("Fetching Nifty 50 data...")
        fetch_nifty_data(data_file)
    else:
        print("Data file already exists. Skipping download.")

    # Step 2: Run Exploratory Data Analysis
    print("\n--- Running Exploratory Data Analysis ---")
    run_eda()

    # Step 3: Run Strategy Analysis
    print("\n--- Running Strategy Analysis ---")
    run_strategy()

    # Step 4: Run Backtest
    print("\n--- Running Backtest ---")
    run_backtest()

    print("\n--- All steps completed successfully! ---")

if __name__ == "__main__":
    main()
