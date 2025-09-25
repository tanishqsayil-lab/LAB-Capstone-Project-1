import sqlite3
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

DB = "weather.sqlite"

def load_data():
    conn = sqlite3.connect(DB)
    df = pd.read_sql("SELECT * FROM weather ORDER BY date", conn, parse_dates=["date"])
    conn.close()
    return df.tail(30).reset_index(drop=True)

def forecast(df):
    if len(df) < 2:
        print("Not enough data for forecasting. Please run fetch_weather.py on multiple days.")
        return

    df["day"] = np.arange(len(df))
    X = df[["day"]]
    y = df["temp"]

    model = LinearRegression()
    model.fit(X, y)

    tomorrow = [[len(df)]]
    pred = model.predict(tomorrow)[0]
    print(f"Predicted temperature for tomorrow: {pred:.2f} °C")

if __name__ == "__main__":
    df = load_data()
    forecast(df)


