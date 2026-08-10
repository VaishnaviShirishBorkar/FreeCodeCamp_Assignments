import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (using all data)
    result = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x_pred = np.arange(df["Year"].min(), 2051)
    y_pred = result.slope * x_pred + result.intercept

    ax.plot(x_pred, y_pred, color="red")

    # Second line of best fit (using data from 2000 onwards)
    recent_df = df[df["Year"] >= 2000]

    recent_result = linregress(
        recent_df["Year"],
        recent_df["CSIRO Adjusted Sea Level"]
    )

    x_recent = np.arange(2000, 2051)
    y_recent = recent_result.slope * x_recent + recent_result.intercept

    ax.plot(x_recent, y_recent, color="green")

    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save and return figure
    fig.savefig("sea_level_plot.png")
    return fig