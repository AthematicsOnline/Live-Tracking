from flask import Flask, render_template
import folium
import pandas as pd
from datetime import datetime

app = Flask(__name__)

CSV_FILE = "gps_data.csv"

def generate_map():
    data = pd.read_csv(CSV_FILE)

    latest = data.iloc[-1]
    lat = latest["latitude"]
    lon = latest["longitude"]

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    my_map = folium.Map(location=[lat, lon], zoom_start=15)

    folium.Marker(
        [lat, lon],
        popup=f"Updated: {current_time}"
    ).add_to(my_map)

    my_map.save("static/map.html")


@app.route("/")
def home():
    generate_map()
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)