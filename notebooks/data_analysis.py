
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/sensor_data.csv")

print("\nSMART AGRICULTURE DATA ANALYSIS")
print("--------------------------------")

# First 5 records
print("\nFirst 5 Records:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Temperature graph
plt.figure(figsize=(10, 5))
plt.plot(df["temperature"])
plt.title("Temperature Monitoring")
plt.xlabel("Record Number")
plt.ylabel("Temperature (C)")
plt.savefig("data/temperature_graph.png")
plt.show()

# Soil moisture graph
plt.figure(figsize=(10, 5))
plt.plot(df["soil_moisture"])
plt.title("Soil Moisture Monitoring")
plt.xlabel("Record Number")
plt.ylabel("Soil Moisture (%)")
plt.savefig("data/soil_moisture_graph.png")
plt.show()

print("\nDATA ANALYSIS COMPLETED!")
