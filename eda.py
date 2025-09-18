import pandas as pd
import matplotlib.pyplot as plt

def load_clean_data(filepath):
    """
    Loads and cleans the Nifty 50 data from the given CSV file.
    """
    # Define the correct column names
    column_names = ['Date', 'Close', 'High', 'Low', 'Open', 'Volume']

    # Load the data, skipping the first 3 rows and using our custom header
    data = pd.read_csv(filepath, skiprows=3, header=None, names=column_names)

    # Convert the 'Date' column to datetime objects
    data['Date'] = pd.to_datetime(data['Date'])

    # Set the 'Date' column as the index
    data.set_index('Date', inplace=True)

    return data

def plot_closing_price(data):
    """
    Plots the closing price and saves it to a file.
    """
    plt.figure(figsize=(14, 7))
    plt.plot(data['Close'], label='Close Price')
    plt.title('Nifty 50 Closing Price Over Last 5 Years')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.savefig('nifty_closing_price.png')
    print("Plot saved to nifty_closing_price.png")

def run_eda_analysis(config):
    """
    Main function to run the EDA.
    """
    data = load_clean_data('nifty_5_years.csv')

    print("Basic Statistics:")
    print(data.describe())

    plot_closing_price(data)

if __name__ == "__main__":
    run_eda_analysis(None) # Config not used here, but passed for consistency
