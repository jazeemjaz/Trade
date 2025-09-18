# Nifty 50 Trading Analysis System

This project is a simple trading analysis system for the Nifty 50 index. It fetches historical data, performs exploratory data analysis (EDA), implements a moving average crossover strategy, and backtests it.

## Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Run the main script:**
    ```bash
    python main.py
    ```
    This will:
    - Fetch the Nifty 50 data if it's not already present.
    - Run the EDA and save a plot of the closing price.
    - Run the strategy analysis and save a plot of the moving average crossover signals.
    - Run the backtest and print the performance metrics.

## Project Structure

- `main.py`: The main entry point for the project.
- `fetch_data.py`: Fetches the Nifty 50 data from Yahoo Finance.
- `eda.py`: Performs exploratory data analysis.
- `strategy.py`: Implements the moving average crossover strategy.
- `backtest.py`: Backtests the trading strategy.
- `requirements.txt`: A file listing the Python dependencies.
- `nifty_5_years.csv`: The downloaded Nifty 50 data (not committed to git).
- `nifty_closing_price.png`: The plot of the closing price (not committed to git).
- `sma_crossover_plot.png`: The plot of the strategy signals (not committed to git).
