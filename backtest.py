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

def main():
    """
    Main function to run the backtest.
    """
    data = load_clean_data('nifty_5_years.csv')
    data = add_moving_averages(data)
    data = generate_signals(data)
    data = backtest_strategy(data)
    calculate_metrics(data)

if __name__ == "__main__":
    main()
