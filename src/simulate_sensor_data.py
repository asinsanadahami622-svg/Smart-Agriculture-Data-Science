
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

records = []
timestamp = datetime.now()

soil_moisture = 65.0

for i in range(500):

    temperature = random.uniform(20, 38)
    humidity = random.uniform(35, 90)

    # Simulate changing soil moisture
    soil_moisture += random.uniform(-4, 2)

    # Hot weather increases evaporation
    soil_moisture -= (temperature - 20) * 0.12

    # Humid conditions slightly reduce moisture loss
    soil_moisture += (humidity - 50) * 0.025

    # Simulate occasional rainfall
    if random.random() < 0.08:
        soil_moisture += random.uniform(10, 25)

    soil_moisture = max(0, min(100, soil_moisture))

    irrigation_needed = (
        1 if soil_moisture < 30 else 0
    )

    records.append({
        "timestamp": timestamp + timedelta(minutes=i * 5),
        "temperature": round(temperature, 2),
        "humidity": round(humidity, 2),
        "soil_moisture": round(soil_moisture, 2),
        "irrigation_needed": irrigation_needed
    })

df = pd.DataFrame(records)

df.to_csv("data/sensor_data.csv", index=False)

print("NEW DATASET GENERATED SUCCESSFULLY!")
print("Total records:", len(df))
print("\nIrrigation Distribution:")
print(df["irrigation_needed"].value_counts())
print("\nDataset saved successfully!")
