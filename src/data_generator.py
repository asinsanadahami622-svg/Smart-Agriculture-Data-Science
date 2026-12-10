
import pandas as pd
import random
import time
from datetime import datetime
import os

# Create data folder
os.makedirs("data", exist_ok=True)

records = []

print("SMART AGRICULTURE DATA COLLECTION")
print("--------------------------------")

for i in range(50):

    temperature = round(random.uniform(20, 35), 2)
    humidity = round(random.uniform(30, 90), 2)
    soil_moisture = random.randint(0, 100)

    record = {
        "timestamp": datetime.now(),
        "temperature": temperature,
        "humidity": humidity,
        "soil_moisture": soil_moisture
    }

    records.append(record)

    print(record)

    time.sleep(1)

# Convert data into DataFrame
df = pd.DataFrame(records)

# Save CSV file
df.to_csv("data/sensor_data.csv", index=False)

print("--------------------------------")
print("DATA COLLECTION COMPLETED!")
print("Total records:", len(df))
print("File saved: data/sensor_data.csv")
