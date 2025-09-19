import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Importar dados
    df = pd.read_csv("epa-sea-level.csv")
    
    # Criar scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])
    
    # Linha de regressão (todos os anos)
    slope, intercept, _, _, _ = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_pred = pd.Series(range(1880, 2051))
    sea_pred = intercept + slope * years_pred
    plt.plot(years_pred, sea_pred, 'r', label="Fit all data")
    
    # Linha de regressão (desde 2000)
    df_recent = df[df["Year"] >= 2000]
    slope2, intercept2, _, _, _ = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    years_recent_pred = pd.Series(range(2000, 2051))
    sea_recent_pred = intercept2 + slope2 * years_recent_pred
    plt.plot(years_recent_pred, sea_recent_pred, 'g', label="Fit since 2000")
    
    # Configurações do gráfico
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()
    
    # Salvar e retornar
    plt.savefig("sea_level_plot.png")
    return plt.gca()
