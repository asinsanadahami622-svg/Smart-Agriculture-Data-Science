
import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/irrigation_model.pkl")

# New sensor readings
new_data = pd.DataFrame({
    "temperature": [32],
    "humidity": [45],
    "soil_moisture": [20]
})

# Predict
prediction = model.predict(new_data)

print("SMART AGRICULTURE PREDICTION")
print("----------------------------")

print("Temperature:", new_data["temperature"].iloc[0], "C")
print("Humidity:", new_data["humidity"].iloc[0], "%")
print("Soil Moisture:", new_data["soil_moisture"].iloc[0], "%")

if prediction[0] == 1:
    print("\nIRRIGATION NEEDED!")
else:
    print("\nIRRIGATION NOT NEEDED!")
