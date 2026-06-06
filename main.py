import pandas as pd

data = {
    "latitude": [6.5244, 6.5248, 6.5252, 6.5257],
    "longitude": [3.3792, 3.3798, 3.3804, 3.3810]
}

df = pd.DataFrame(data)
df.to_csv("gps_data.csv", index=False)

print("CSV file created successfully")