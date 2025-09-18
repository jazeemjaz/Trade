import numpy as np
import pandas as pd
from eda import load_clean_data
from strategy import add_moving_averages, generate_signals

def backtest_strategy(data):
    """
    Backtests the moving average crossover strategy.
    """
    # Calculate daily returns
    data['Returns'] = data['Close'].pct_change()

    # Calculate strategy returns
    data['Strategy_Returns'] = data['Returns'] * data['Signal'].shift(1)

    # Calculate cumulative returns
    data['Cumulative_Returns'] = (1 + data['Strategy_Returns']).cumprod()

    return data

def calculate_metrics(data):
    """
    Calculates and prints key performance metrics.
    """
    total_return = data['Cumulative_Returns'].iloc[-1] - 1

    # Sharpe Ratio
    # Assuming risk-free rate is 0
    sharpe_ratio = (data['Strategy_Returns'].mean() / data['Strategy_Returns'].std()) * np.sqrt(252)

    # Maximum Drawdown
    cumulative_returns = data['Cumulative_Returns']
    peak = cumulative_returns.expanding(min_periods=1).max()
    drawdown = (cumulative_returns/peak) - 1
    max_drawdown = drawdown.min()

    print(f"Total Return: {total_return:.2%}")
    print(f"Sharpe Ratio: {sharpe_ratio:.2f}")
    print(f"Maximum Drawdown: {max_drawdown:.2%}")

def run_backtest_analysis(config):
    """
    Main function to run the backtest.
    """
    short_window = config['strategy']['short_window']
    long_window = config['strategy']['long_window']

    data = load_clean_data('nifty_5_years.csv') # Assuming the data file name is consistent
    data = add_moving_averages(data, short_window, long_window)
    data = generate_signals(data, short_window, long_window)
    data = backtest_strategy(data)
    calculate_metrics(data)

if __name__ == "__main__":
    default_config = {
        'strategy': {
            'short_window': 50,
            'long_window': 200
        }
    }
    run_backtest_analysis(default_config)
