
import requests
import sqlite3
import datetime
import sys

API_KEY = "28818f972c76225d4adfc44becf866ab"  
CITY = "Mumbai"
DB = "weather.sqlite"

def create_table():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS weather (
            date TEXT PRIMARY KEY,
            temp REAL,
            humidity REAL,
            pressure REAL
        )
    ''')
    conn.commit()
    conn.close()

def fetch_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        print("ERROR fetching API:", e)
        sys.exit(1)

    today = datetime.date.today().isoformat()
    main = data.get("main", {})
    temp = main.get("temp")
    humidity = main.get("humidity")
    pressure = main.get("pressure")

    if temp is None:
        print("No temperature in API response. Response:", data)
        sys.exit(1)

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("INSERT OR REPLACE INTO weather (date, temp, humidity, pressure) VALUES (?, ?, ?, ?)",
                (today, temp, humidity, pressure))
    conn.commit()
    conn.close()
    print(f"Saved {today}: temp={temp}, humidity={humidity}, pressure={pressure}")

if __name__ == "__main__":
    create_table()
    fetch_weather()
