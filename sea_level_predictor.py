import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(
    df['Year'],
    df['CSIRO Adjusted Sea Level']
    )
    plt.show()
    
    # Create first line of best fit
    result = linregress(
    df['Year'],
    df['CSIRO Adjusted Sea Level']
)
    x_pred = np.arange(1880,2051)
    y_pred = result.slope * x_pred + result.intercept
    plt.scatter(
    df["Year"],
    df["CSIRO Adjusted Sea Level"]
)
    plt.plot(x_pred, y_pred)
    plt.show()


    
    # Create second line of best fit
    recent_df = df[df['Year'] >= 2000]
    recent_result = linregress(
    recent_df["Year"],
    recent_df["CSIRO Adjusted Sea Level"]
)
    x_recent = np.arange(2000,2051)
    y_recent = (recent_result.slope * x_recent + recent_result.intercept)

    # Add labels and title
    plt.scatter(
    df["Year"],
    df["CSIRO Adjusted Sea Level"]
)

    plt.plot(x_pred, y_pred)

    plt.plot(x_recent, y_recent)
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    plt.show()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()