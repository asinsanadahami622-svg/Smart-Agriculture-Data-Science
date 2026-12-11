# 🌱 Smart Agriculture – IoT & Data Science Prediction System

An IoT and Machine Learning based Smart Agriculture project that monitors environmental conditions and predicts whether irrigation is needed using temperature, humidity, and soil moisture data.

The project combines a **Random Forest Machine Learning model**, **Arduino Uno sensor simulation using Wokwi**, and an interactive **Streamlit dashboard** to demonstrate a smart irrigation monitoring system.

---

## 📊 Dashboard Preview

### Main Dashboard
![Live Dashboard](screenshots/live_dashboard.png)

### Analytics
![Live Analytics](screenshots/live_analytics.png)

### Irrigation Prediction
![Live Prediction](screenshots/live_prediction.png)

---

## 🎯 Project Objectives

- Monitor agricultural environmental conditions.
- Analyse temperature, humidity, and soil moisture.
- Develop a Machine Learning model to predict irrigation requirements.
- Integrate simulated IoT sensor readings with Python.
- Display sensor readings and predictions through an interactive dashboard.
- Explore how Data Science and IoT can support smart agriculture.

## ✨ Key Features

- **Sensor Data Generation:** Generate a simulated agricultural sensor dataset.
- **Data Quality Checking:** Identify and examine data quality issues.
- **Data Preparation:** Prepare data for Machine Learning.
- **Exploratory Data Analysis:** Analyse sensor variables and relationships.
- **Machine Learning:** Train a Random Forest classification model.
- **Irrigation Prediction:** Predict whether irrigation is required.
- **IoT Integration:** Receive live simulated sensor readings through Wokwi and an Arduino Uno.
- **Live Dashboard:** Monitor sensor values and predictions in Streamlit.
- **Data Visualisation:** Display interactive charts and analytics.
- **CSV Export:** Download live sensor history.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Joblib | Model saving and loading |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| PySerial | Serial communication |
| Arduino Uno | Simulated IoT microcontroller |
| Wokwi | Arduino and sensor simulation |

## 📁 Dataset Description

The project uses a simulated dataset containing **500 records**.

### Input Features

| Feature | Description |
|---|---|
| Temperature | Environmental temperature |
| Humidity | Environmental humidity |
| Soil Moisture | Soil moisture level |

### Target Variable

| Target | Description |
|---|---|
| `irrigation_needed` | Indicates whether irrigation is required (0 or 1) |

- `0` – Irrigation not required.
- `1` – Irrigation required.

**Dataset limitation:** The target labels are generated using a simplified soil-moisture rule. Therefore, the model's performance does not demonstrate real-world agricultural prediction accuracy.

## 🤖 Machine Learning Model

The project uses a **Random Forest Classifier**.

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of Estimators | 100 |
| Random State | 42 |
| Model File | `models/irrigation_model.pkl` |
| Initial Test Accuracy | 100% |

The initial test accuracy is based on the synthetic dataset and its rule-generated labels. Further testing with real agricultural sensor data is required before practical deployment.

## 📡 IoT Sensor Integration

The project uses Wokwi to simulate an Arduino-based agricultural monitoring system.

### Simulated Hardware Components

- Arduino Uno
- DHT22 Temperature and Humidity Sensor
- Potentiometer to simulate soil moisture

### Sensor Connections

| Component | Arduino Pin |
|---|---|
| DHT22 Data | D2 |
| Soil Moisture Simulation | A0 |

The Arduino sends sensor readings through serial communication in CSV format:

```text
temperature,humidity,soil_moisture
24.00,40.00,51
25.00,42.00,65
```

The Python application receives these readings through the Wokwi RFC2217 serial bridge on port `4000`, processes the values, and sends them to the trained Machine Learning model for irrigation prediction.

**Note:** The current implementation uses Wokwi simulation. Physical hardware testing has not been established.

## 🖥️ Streamlit Dashboard

The dashboard provides the following sections:

1. **Dashboard** – Sensor monitoring, irrigation predictions, KPI cards, and live charts.
2. **Analytics** – Statistical analysis, correlation heatmap, and visualisations.
3. **Dataset** – Dataset exploration and downloadable data.
4. **About Project** – Project objectives, technologies, and system information.

## 🏗️ System Architecture

The project contains two connected workflows: model development and live IoT prediction.

![Smart Agriculture System Architecture](docs/system_architecture.png)

```mermaid
flowchart TD
    subgraph ML["Machine Learning Development"]
        A["Simulated Sensor Dataset"]
        B["Data Quality Checks"]
        C["Data Preparation and EDA"]
        D["Random Forest Training"]
        E["Saved ML Model"]
        A --> B --> C --> D --> E
    end

    subgraph IOT["Live IoT Monitoring"]
        F["Wokwi Arduino Uno"]
        G["DHT22 and Potentiometer"]
        H["Serial Data - RFC2217"]
        I["Python Sensor Reader"]
        J["Live Sensor Values"]
        K["Irrigation Prediction"]
        L["Streamlit Dashboard"]
        M["Live Charts and CSV Export"]

        F --> G --> H --> I --> J
        J --> K
        E --> K
        K --> L --> M
    end
```

## 📂 Project Structure

```text
Smart-Agriculture-Data-Science/
│
├── Dashboard/
│   ├── app.py
│   └── agriculture_banner.png
│
├── data/
│   ├── sensor_data.csv
│   ├── prepared_data.csv
│   ├── correlation_heatmap.png
│   └── temperature_graph.png
│
├── models/
│   └── irrigation_model.pkl
│
├── notebooks/
│   └── data_analysis.py
│
├── screenshots/
│   ├── dashboard_preview.png
│   ├── analytics.png
│   └── prediction.png
│
├── src/
│   ├── correlation_analysis.py
│   ├── data_generator.py
│   ├── data_quality.py
│   ├── predict.py
│   ├── prepare_data.py
│   ├── read_arduino.py
│   ├── simulate_sensor_data.py
│   └── train_model.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/asinsanadahami622-svg/Smart-Agriculture-Data-Science.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart-Agriculture-Data-Science
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

## 🚀 Running the Dashboard

Start the Streamlit application:

```bash
streamlit run Dashboard/app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## 🔌 Running Live IoT Sensor Monitoring

To receive live sensor readings:

1. Open the Arduino project in VS Code with the Wokwi extension.
2. Make sure the Arduino Uno, DHT22, and potentiometer simulation is configured.
3. Ensure the Wokwi RFC2217 serial bridge uses port `4000`.
4. Start the Wokwi simulator.
5. Keep the simulator running.
6. Start the Streamlit dashboard.

The dashboard will attempt to receive sensor readings and display live values and irrigation predictions.

**Important:** The Wokwi simulator must remain active while using live sensor monitoring.

## 🔮 Future Improvements

- Integrate real agricultural sensor hardware.
- Collect real-world agricultural datasets.
- Improve model generalisation and prediction performance.
- Integrate weather information.
- Develop automated irrigation control.
- Perform field testing in real agricultural environments.

## 👩‍💻 Author

Developed as an academic and portfolio project exploring the combination of:

**Data Science | Machine Learning | IoT | Smart Agriculture**

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation.