# visualize.py
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB = "weather.sqlite"

def load_data():
    conn = sqlite3.connect(DB)
    df = pd.read_sql("SELECT * FROM weather ORDER BY date", conn, parse_dates=["date"])
    conn.close()
    return df

def plot_weather(df):
    plt.figure(figsize=(8,4))
    plt.plot(df["date"], df["temp"], marker="o")
    plt.xticks(rotation=45)
    plt.title("Temperature Trend - Last 30 Days")
    plt.ylabel("Temperature (°C)")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    df = load_data()
    print(df)
    plot_weather(df)
