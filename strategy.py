import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from eda import load_clean_data

def add_moving_averages(data, short_window=50, long_window=200):
    """
    Adds short and long moving averages to the DataFrame.
    """
    data['SMA_short'] = data['Close'].rolling(window=short_window, min_periods=1).mean()
    data['SMA_long'] = data['Close'].rolling(window=long_window, min_periods=1).mean()
    return data

def generate_signals(data):
    """
    Generates buy and sell signals based on moving average crossover.
    """
    data['Signal'] = 0.0
    data['Signal'][50:] = np.where(data['SMA_short'][50:] > data['SMA_long'][50:], 1.0, 0.0)
    data['Position'] = data['Signal'].diff()
    return data

def plot_strategy(data):
    """
    Plots the closing price, moving averages, and buy/sell signals.
    """
    plt.figure(figsize=(14, 7))
    plt.plot(data['Close'], label='Close Price')
    plt.plot(data['SMA_short'], label='50-Day SMA')
    plt.plot(data['SMA_long'], label='200-Day SMA')

    # Plot buy signals
    plt.plot(data[data['Position'] == 1].index,
             data['SMA_short'][data['Position'] == 1],
             '^', markersize=10, color='g', lw=0, label='Buy Signal')

    # Plot sell signals
    plt.plot(data[data['Position'] == -1].index,
             data['SMA_short'][data['Position'] == -1],
             'v', markersize=10, color='r', lw=0, label='Sell Signal')

    plt.title('Nifty 50 - Moving Average Crossover Strategy')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.savefig('sma_crossover_plot.png')
    print("Strategy plot saved to sma_crossover_plot.png")


def main():
    """
    Main function to run the strategy analysis.
    """
    data = load_clean_data('nifty_5_years.csv')
    data = add_moving_averages(data)
    data = generate_signals(data)
    plot_strategy(data)

if __name__ == "__main__":
    main()
