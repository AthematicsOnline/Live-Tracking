import pandas as pd
import time
import random
import os

CSV_FILE = "gps_data.csv"

lat = 6.5244
lon = 3.3792

while True:
    try:
        lat += random.uniform(0.0001, 0.0005)
        lon += random.uniform(0.0001, 0.0005)

        df = pd.read_csv(CSV_FILE)

        new_row = pd.DataFrame([[lat, lon]], columns=["latitude", "longitude"])
        df = pd.concat([df, new_row], ignore_index=True)

        df = df.tail(100)

        df.to_csv(CSV_FILE, index=False)

        print("Location Updated")

    except PermissionError:
        print("CSV busy, waiting...")

    time.sleep(5)