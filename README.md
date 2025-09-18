# Nifty 50 Trading Analysis System

This project is a configurable trading analysis system. It fetches historical data for a given ticker, performs exploratory data analysis (EDA), implements a moving average crossover strategy, and backtests it.

The system is controlled by a `config.yaml` file, which allows you to easily change the parameters for the analysis.

## Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

1.  **Configure the analysis:**
    - Open the `config.yaml` file.
    - Modify the parameters as needed (see Configuration section below).

2.  **Run the main script:**
    ```bash
    python main.py
    ```
    This will:
    - Fetch the historical data based on your configuration if it's not already present.
    - Run the EDA and save a plot of the closing price.
    - Run the strategy analysis and save a plot of the moving average crossover signals.
    - Run the backtest and print the performance metrics.

## Configuration

The `config.yaml` file has two main sections: `data` and `strategy`.

### Data Configuration
```yaml
data:
  ticker: "^NSEI"  # The ticker symbol to analyze (e.g., "^NSEI" for Nifty 50)
  period: "5y"      # The period of data to fetch (e.g., "1y", "5y", "max")
  interval: "1d"    # The data interval (e.g., "1d" for daily, "1h" for hourly)
```

### Strategy Configuration
```yaml
strategy:
  short_window: 50  # The window for the short-term moving average
  long_window: 200   # The window for the long-term moving average
```

## Project Structure

- `main.py`: The main entry point for the project.
- `config.yaml`: The configuration file for the analysis.
- `fetch_data.py`: Fetches the historical data from Yahoo Finance.
- `eda.py`: Performs exploratory data analysis.
- `strategy.py`: Implements the moving average crossover strategy.
- `backtest.py`: Backtests the trading strategy.
- `requirements.txt`: A file listing the Python dependencies.
- `nifty_5_years.csv`: The downloaded data (not committed to git).
- `nifty_closing_price.png`: The plot of the closing price (not committed to git).
- `sma_crossover_plot.png`: The plot of the strategy signals (not committed to git).
