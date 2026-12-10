import pandas as pd

df = pd.read_csv("data/sensor_data.csv")

print("DATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 RECORDS:")
print(df.head())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\nIRRIGATION DISTRIBUTION:")
print(df["irrigation_needed"].value_counts())

print("\nDATA QUALITY CHECK COMPLETED!")