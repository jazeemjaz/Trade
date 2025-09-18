import os
import yaml
from fetch_data import fetch_data
from eda import run_eda_analysis
from strategy import run_strategy_analysis
from backtest import run_backtest_analysis

def main():
    """
    Main entry point for the trading analysis system.
    """
    # Load configuration
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)

    data_file = "nifty_5_years.csv" # We can make this configurable later if needed

    # Step 1: Fetch data if it doesn't exist
    if not os.path.exists(data_file):
        print("Fetching data...")
        fetch_data(
            ticker=config['data']['ticker'],
            period=config['data']['period'],
            interval=config['data']['interval'],
            filename=data_file
        )
    else:
        print("Data file already exists. Skipping download.")

    # Step 2: Run Exploratory Data Analysis
    print("\n--- Running Exploratory Data Analysis ---")
    run_eda_analysis(config)

    # Step 3: Run Strategy Analysis
    print("\n--- Running Strategy Analysis ---")
    run_strategy_analysis(config)

    # Step 4: Run Backtest
    print("\n--- Running Backtest ---")
    run_backtest_analysis(config)

    print("\n--- All steps completed successfully! ---")

if __name__ == "__main__":
    main()
