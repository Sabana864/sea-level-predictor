import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")

    # Scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # -------- FIRST LINE (1880–latest) --------
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])

    years_extended = range(df['Year'].min(), 2051)
    line1 = res.slope * years_extended + res.intercept

    plt.plot(years_extended, line1, 'r')

    # -------- SECOND LINE (2000–latest) --------
    df_recent = df[df['Year'] >= 2000]

    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])

    years_recent = range(2000, 2051)
    line2 = res_recent.slope * years_recent + res_recent.intercept

    plt.plot(years_recent, line2, 'g')

    # Labels & title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    return plt.gca()