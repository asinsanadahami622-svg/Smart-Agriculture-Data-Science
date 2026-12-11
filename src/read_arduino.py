
import serial
import pandas as pd
import joblib
from datetime import datetime

# Load trained Machine Learning model
model = joblib.load("models/irrigation_model.pkl")

# Connect to Wokwi Arduino Simulator
ser = serial.serial_for_url(
    "rfc2217://localhost:4000",
    baudrate=9600,
    timeout=5
)

print("SMART AGRICULTURE - LIVE SENSOR SYSTEM")
print("--------------------------------------")
print("Waiting for Arduino sensor data...\n")

while True:
    try:
        line = ser.readline().decode("utf-8").strip()

        if not line or line.startswith("temperature"):
            continue

        values = line.split(",")

        if len(values) != 3:
            continue

        temperature, humidity, soil_moisture = map(float, values)

        sensor_data = pd.DataFrame([{
            "temperature": temperature,
            "humidity": humidity,
            "soil_moisture": soil_moisture
        }])

        prediction = model.predict(sensor_data)[0]

        print("Temperature:", temperature, "°C")
        print("Humidity:", humidity, "%")
        print("Soil Moisture:", soil_moisture, "%")

        if prediction == 1:
            print("Irrigation: REQUIRED 💧")
        else:
            print("Irrigation: NOT REQUIRED 🌱")

        print("--------------------------------------")

    except KeyboardInterrupt:
        print("\nSystem stopped.")
        ser.close()
        break

    except Exception as error:
        print("Error:", error)