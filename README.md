# 🌱 Smart Agriculture – IoT & Data Science Prediction System

### 🌿 Dashboard Preview

![Smart Agriculture Dashboard](screenshots/dashboard_preview.png)

An intelligent agriculture project that uses simulated IoT sensor data and Machine Learning to predict whether irrigation is needed.

## 📌 Project Overview

This project demonstrates how Internet of Things (IoT) and Data Science can support smart farming.

The system analyzes:
- 🌡️ Temperature
- 💧 Humidity
- 🌱 Soil Moisture

A Machine Learning model predicts whether the crops need irrigation based on these sensor readings.

**Note:** This project currently uses simulated sensor data. It is a prototype and has not yet been validated using real-world farm data.

## 🎯 Project Objectives

- Simulate IoT sensor data.
- Analyze environmental conditions.
- Perform data cleaning and quality checks.
- Explore relationships between sensor variables.
- Train a Machine Learning classification model.
- Predict irrigation requirements.
- Visualize results using an interactive dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Joblib | Model saving and loading |
| Streamlit | Interactive dashboard |
| Wokwi | IoT simulation |

## 📊 Dataset Information

The project uses a simulated dataset containing 500 sensor records.

| Feature | Description |
|---|---|
| Temperature | Environmental temperature |
| Humidity | Air humidity |
| Soil Moisture | Soil moisture reading |
| Irrigation Needed | Target variable (0 or 1) |

Target values:

- `0` – Irrigation not needed
- `1` – Irrigation needed

The target was generated using a soil moisture threshold. Therefore, the model's results should not be interpreted as proof of real-world prediction accuracy.

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

Model configuration:
- Number of estimators: 100
- Random state: 42

The initial test evaluation achieved 100% accuracy on the simulated dataset. This result is expected because the target labels were generated using a simple soil-moisture rule.

Real-world sensor data and field testing are required to evaluate practical performance.

## 📈 Project Features

- Simulated IoT sensor data generation.
- Data quality checking.
- Data analysis and correlation visualization.
- Machine Learning model training.
- Irrigation prediction.
- Interactive Streamlit dashboard.
- Sensor value analysis and visualizations.

## 🖥️ Dashboard

The project includes an interactive dashboard built with Streamlit.

It provides:
- Sensor readings.
- Irrigation predictions.
- Data visualizations.
- Dataset exploration.
- Project information.

## 📸 Dashboard Gallery

### 🌿 Main Dashboard

![Main Dashboard](screenshots/dashboard_preview.png)

### 📊 Data Analytics

![Analytics Dashboard](screenshots/analytics.png)

### 🤖 Irrigation Prediction

![Prediction Dashboard](screenshots/prediction.png)

## 🏗️ System Architecture

The following diagram illustrates the complete workflow of the Smart Agriculture system.

```mermaid
flowchart TD
    A["IoT Sensor Simulation<br/>Wokwi - DHT22 - Potentiometer"]
    B["Python Data Generation"]
    C["Simulated Sensor Dataset<br/>500 Records"]
    D["Data Quality & Cleaning"]
    E["Data Analysis & Visualization"]
    F["Data Preparation"]
    G["Random Forest Model Training"]
    H["Saved Model<br/>irrigation_model.pkl"]
    I["Irrigation Prediction"]
    J["Streamlit Interactive Dashboard"]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    F --> G
    G --> H
    H --> I
    I --> J
```

## 📁 Project Structure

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
│   ├── data_generator.py
│   ├── simulate_sensor_data.py
│   ├── data_quality.py
│   ├── correlation_analysis.py
│   ├── prepare_data.py
│   ├── train_model.py
│   └── predict.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/asinsanadahami622-svg/Smart-Agriculture-Data-Science.git
```

### 2. Navigate to the project folder

```bash
cd Smart-Agriculture-Data-Science
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the dashboard

```bash
streamlit run Dashboard/app.py
```

## 🔬 Future Improvements

- Collect real-time sensor data from physical IoT devices.
- Integrate Arduino-based sensor systems.
- Improve prediction performance using real agricultural datasets.
- Add weather data integration.
- Develop automated irrigation control.
- Test the system in real farming environments.

## 👩‍💻 Author

Developed as a Smart Agriculture, IoT and Data Science project.

---

⭐ If you find this project interesting, consider giving it a star!