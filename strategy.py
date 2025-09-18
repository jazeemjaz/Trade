import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from eda import load_clean_data

def add_moving_averages(data, short_window=50, long_window=200):
    """
    Adds short and long moving averages to the DataFrame.
    """
    data[f'SMA_{short_window}'] = data['Close'].rolling(window=short_window, min_periods=1).mean()
    data[f'SMA_{long_window}'] = data['Close'].rolling(window=long_window, min_periods=1).mean()
    return data

def generate_signals(data, short_window=50, long_window=200):
    """
    Generates buy and sell signals based on moving average crossover.
    """
    data['Signal'] = 0.0
    data['Signal'][short_window:] = np.where(data[f'SMA_{short_window}'][short_window:] > data[f'SMA_{long_window}'][short_window:], 1.0, 0.0)
    data['Position'] = data['Signal'].diff()
    return data

def plot_strategy(data, short_window=50, long_window=200):
    """
    Plots the closing price, moving averages, and buy/sell signals.
    """
    plt.figure(figsize=(14, 7))
    plt.plot(data['Close'], label='Close Price')
    plt.plot(data[f'SMA_{short_window}'], label=f'{short_window}-Day SMA')
    plt.plot(data[f'SMA_{long_window}'], label=f'{long_window}-Day SMA')

    # Plot buy signals
    plt.plot(data[data['Position'] == 1].index,
             data[f'SMA_{short_window}'][data['Position'] == 1],
             '^', markersize=10, color='g', lw=0, label='Buy Signal')

    # Plot sell signals
    plt.plot(data[data['Position'] == -1].index,
             data[f'SMA_{short_window}'][data['Position'] == -1],
             'v', markersize=10, color='r', lw=0, label='Sell Signal')

    plt.title('Moving Average Crossover Strategy')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.savefig('sma_crossover_plot.png')
    print("Strategy plot saved to sma_crossover_plot.png")


def run_strategy_analysis(config):
    """
    Main function to run the strategy analysis.
    """
    short_window = config['strategy']['short_window']
    long_window = config['strategy']['long_window']

    data = load_clean_data(f"nifty_5_years.csv") # Assuming the data file name is consistent
    data = add_moving_averages(data, short_window, long_window)
    data = generate_signals(data, short_window, long_window)
    plot_strategy(data, short_window, long_window)

if __name__ == "__main__":
    # Example of how to run this directly
    default_config = {
        'strategy': {
            'short_window': 50,
            'long_window': 200
        }
    }
    run_strategy_analysis(default_config)
